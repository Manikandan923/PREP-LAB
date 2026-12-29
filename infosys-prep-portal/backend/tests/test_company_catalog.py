import contextlib
import io
import json
import re
import sys
import unittest
from pathlib import Path

from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import Session

from fastapi import HTTPException
from fastapi.security import HTTPAuthorizationCredentials

from app.api.companies import get_company, list_companies, list_company_problems, sync_company_catalog
from app.api.problems import list_problems
from app.db import Base
from app.company_problem_bank import COMPANY_PROBLEMS
from app.models import Company, CompanyProblem, Hint, Problem, TestCase, Topic, User, UserProblemProgress
from app.seed import ensure_advanced_problem_difficulty_sqlite, seed_bank
from app.api.deps import optional_user

BANK_PATH = Path(__file__).resolve().parents[2] / 'database' / 'problem_bank.json'


def run_reference_solution(problem, input_data):
    output = io.BytesIO()
    stdout = io.TextIOWrapper(output, encoding='utf-8')
    stdin = io.TextIOWrapper(io.BytesIO(input_data.encode('utf-8')))
    namespace = {'__name__': '__main__'}
    with contextlib.redirect_stdout(stdout):
        previous_stdin = sys.stdin
        sys.stdin = stdin
        try:
            exec(compile(problem['solution'], problem['slug'], 'exec'), namespace)
        finally:
            sys.stdin = previous_stdin
    stdout.flush()
    return output.getvalue().decode('utf-8').replace('\r\n', '\n').strip()


class CompanyCatalogTests(unittest.TestCase):
    def setUp(self):
        self.engine = create_engine('sqlite:///:memory:')
        Base.metadata.create_all(self.engine)
        self.db = Session(self.engine)
        bank = json.loads(BANK_PATH.read_text(encoding='utf-8'))
        seed_bank(self.db, bank)
        self.user = User(
            id=1,
            name='Practice User',
            email='practice@example.com',
            password_hash='test-hash',
            role='student',
        )
        self.db.add(self.user)
        self.db.commit()

    def tearDown(self):
        self.db.close()
        self.engine.dispose()

    def test_seed_creates_all_company_portals_with_real_problem_counts(self):
        portals = list_companies(self.db, self.user)

        self.assertEqual(len(portals), 7)
        self.assertTrue(all(portal['total_problems'] > 0 for portal in portals))
        self.assertEqual(
            {portal['slug'] for portal in portals},
            {'infosys', 'tcs', 'accenture', 'capgemini', 'cognizant', 'wipro', 'general-coding'},
        )
        for portal in portals:
            self.assertEqual(portal['total_problems'], sum(portal['difficulty_counts'].values()))
            self.assertIn('company-style practice', portal['question_scope'].lower())
            self.assertGreaterEqual(portal['total_problems'], 100)
            for difficulty in ('easy', 'medium', 'hard', 'advanced'):
                self.assertGreaterEqual(portal['difficulty_counts'][difficulty], 25)

    def test_company_portals_and_problem_lists_are_available_without_auth(self):
        portals = list_companies(self.db, user=None)
        self.assertEqual(len(portals), 7)
        self.assertTrue(all(portal['total_problems'] >= 100 for portal in portals))

        result = list_company_problems(
            'infosys',
            difficulty=None,
            search=None,
            topic=None,
            category=None,
            status=None,
            track=None,
            limit=25,
            offset=0,
            db=self.db,
            user=None,
        )
        self.assertGreaterEqual(result['total'], 100)
        self.assertTrue(result['problems'])
        self.assertTrue(all(not problem['is_solved'] for problem in result['problems']))

    def test_invalid_token_does_not_block_public_company_browsing(self):
        credentials = HTTPAuthorizationCredentials(
            scheme='Bearer',
            credentials='expired-or-malformed-token',
        )
        self.assertIsNone(optional_user(creds=credentials, db=self.db))

    def test_anonymous_users_must_authenticate_for_progress_filters(self):
        with self.assertRaises(HTTPException) as raised:
            list_company_problems(
                'infosys',
                difficulty=None,
                search=None,
                topic=None,
                category=None,
                status='solved',
                track=None,
                limit=25,
                offset=0,
                db=self.db,
                user=None,
            )
        self.assertEqual(raised.exception.status_code, 401)

    def test_problem_mappings_are_idempotent_and_filterable_by_company_category(self):
        count_before = self.db.scalar(select(func.count(CompanyProblem.id)))
        sync_company_catalog(self.db)
        self.db.flush()
        self.assertEqual(self.db.scalar(select(func.count(CompanyProblem.id))), count_before)

        portal = get_company('infosys', self.db, self.user)
        category = portal['question_categories'][0]
        result = list_company_problems(
            'infosys',
            difficulty=None,
            search=None,
            topic=None,
            category=category,
            status=None,
            track=None,
            limit=200,
            offset=0,
            db=self.db,
            user=self.user,
        )

        self.assertGreater(result['total'], 0)
        self.assertTrue(all(item['category_slug'] == category for item in result['problems']))
        self.assertTrue(all(item['source_type'] == 'Company-Style Practice' for item in result['problems']))

    def test_advanced_difficulty_and_track_filters_are_available(self):
        result = list_company_problems(
            'tcs',
            difficulty='advanced',
            search=None,
            topic=None,
            category=None,
            status=None,
            track='sp',
            limit=200,
            offset=0,
            db=self.db,
            user=self.user,
        )
        self.assertGreaterEqual(result['total'], 25)
        self.assertTrue(all(item['difficulty'] == 'advanced' for item in result['problems']))
        self.assertTrue(all(item['track_slug'] == 'sp' for item in result['problems']))

    def test_company_style_problems_are_assigned_only_to_their_company(self):
        assignments = self.db.execute(
            select(Problem.slug, Company.slug)
            .join(CompanyProblem, CompanyProblem.problem_id == Problem.id)
            .join(Company, Company.id == CompanyProblem.company_id)
            .where(Problem.slug.in_([problem['slug'] for problem in COMPANY_PROBLEMS]))
        ).all()
        assigned_company = {problem_slug: company_slug for problem_slug, company_slug in assignments}

        self.assertEqual(len(assignments), len(COMPANY_PROBLEMS))
        for problem in COMPANY_PROBLEMS:
            self.assertEqual(assigned_company[problem['slug']], problem['company'])

        company_problem_sets = {}
        for problem_slug, company_slug in self.db.execute(
            select(Problem.slug, Company.slug)
            .join(CompanyProblem, CompanyProblem.problem_id == Problem.id)
            .join(Company, Company.id == CompanyProblem.company_id)
        ):
            company_problem_sets.setdefault(company_slug, set()).add(problem_slug)
        slugs = list(company_problem_sets)
        for index, slug in enumerate(slugs):
            for other_slug in slugs[index + 1:]:
                self.assertFalse(
                    company_problem_sets[slug] & company_problem_sets[other_slug],
                    f'{slug} and {other_slug} should not share assigned problems',
                )

    def test_company_specific_problems_remain_exclusive_to_their_portal(self):
        generic_problems = list_problems(
            round_slug='round-1',
            level_slug=None,
            track=None,
            topic=None,
            difficulty=None,
            pattern=None,
            db=self.db,
            user=self.user,
        )
        self.assertTrue(all(not problem.slug.startswith('company-') for problem in generic_problems))

    def test_authored_problem_bank_has_25_exclusive_problems_per_difficulty(self):
        counts = self.db.execute(
            select(Company.slug, Problem.difficulty, func.count(Problem.id))
            .join(CompanyProblem, CompanyProblem.company_id == Company.id)
            .join(Problem, Problem.id == CompanyProblem.problem_id)
            .where(Problem.slug.in_([problem['slug'] for problem in COMPANY_PROBLEMS]))
            .group_by(Company.slug, Problem.difficulty)
        ).all()
        observed = {(company, difficulty): count for company, difficulty, count in counts}
        for company in (
            'infosys', 'tcs', 'accenture', 'capgemini',
            'cognizant', 'wipro', 'general-coding',
        ):
            for difficulty in ('easy', 'medium', 'hard', 'advanced'):
                self.assertGreaterEqual(
                    observed.get((company, difficulty), 0),
                    25,
                    f'{company} needs at least 25 {difficulty} questions',
                )

    def test_company_problem_samples_and_tests_match_their_reference_solutions(self):
        for problem in COMPANY_PROBLEMS:
            cases = [
                (problem['sample_input'], problem['sample_output']),
                *((input_data, expected) for input_data, expected, _ in problem['tests']),
            ]
            for input_data, expected in cases:
                self.assertEqual(
                    run_reference_solution(problem, input_data),
                    expected.strip(),
                    f"{problem['slug']} failed for input {input_data!r}",
                )

    def test_reseeding_refreshes_company_problem_cases_without_duplicates(self):
        bank = json.loads(BANK_PATH.read_text(encoding='utf-8'))
        seed_bank(self.db, bank)

        for problem in COMPANY_PROBLEMS:
            seeded_problem = self.db.scalar(select(Problem).where(Problem.slug == problem['slug']))
            self.assertIsNotNone(seeded_problem)
            self.assertEqual(
                self.db.scalar(select(func.count(Hint.id)).where(Hint.problem_id == seeded_problem.id)),
                3,
            )
            self.assertEqual(
                self.db.scalar(select(func.count(TestCase.id)).where(TestCase.problem_id == seeded_problem.id)),
                len(problem['tests']),
            )

    def test_solved_progress_uses_only_the_portals_mapped_questions(self):
        company = self.db.scalar(select(Company).where(Company.slug == 'tcs'))
        mapping = self.db.scalar(
            select(CompanyProblem).where(CompanyProblem.company_id == company.id)
        )
        self.db.add(UserProblemProgress(
            user_id=self.user.id,
            problem_id=mapping.problem_id,
            attempts=1,
            solved=True,
        ))
        outside_tcs = self.db.scalar(
            select(Problem)
            .join(CompanyProblem, CompanyProblem.problem_id == Problem.id)
            .join(Company, Company.id == CompanyProblem.company_id)
            .where(Company.slug == 'cognizant')
            .limit(1)
        )
        self.db.add(UserProblemProgress(
            user_id=self.user.id,
            problem_id=outside_tcs.id,
            attempts=1,
            solved=True,
        ))
        self.db.commit()

        tcs = get_company('tcs', self.db, self.user)
        infosys = get_company('infosys', self.db, self.user)

        self.assertEqual(tcs['solved_problems'], 1)
        self.assertEqual(tcs['progress_pct'], round(100 / tcs['total_problems']))
        self.assertEqual(infosys['solved_problems'], 0)


class SQLiteDifficultyMigrationTests(unittest.TestCase):
    def test_existing_difficulty_check_is_migrated_to_accept_advanced(self):
        engine = create_engine('sqlite:///:memory:')
        try:
            Base.metadata.create_all(engine)
            with engine.connect() as connection:
                current_ddl = connection.exec_driver_sql(
                    "SELECT sql FROM sqlite_master WHERE type='table' AND name='problems'"
                ).scalar_one()
                old_ddl = re.sub(
                    r'difficulty VARCHAR\(\d+\) NOT NULL',
                    "difficulty VARCHAR(6) NOT NULL "
                    "CHECK (difficulty IN ('easy', 'medium', 'hard'))",
                    current_ddl,
                )
                self.assertNotEqual(old_ddl, current_ddl)
                connection.exec_driver_sql('DROP TABLE problems')
                connection.exec_driver_sql(old_ddl)
                connection.commit()

            with Session(engine) as db:
                topic = Topic(name='Arrays', category='round1')
                db.add(topic)
                db.flush()
                db.add(Problem(
                    title='Existing',
                    slug='existing',
                    statement='Existing problem',
                    difficulty='hard',
                    topic_id=topic.id,
                ))
                db.commit()

            ensure_advanced_problem_difficulty_sqlite(engine)
            with Session(engine) as db:
                existing = db.get(Problem, 1)
                self.assertEqual(existing.difficulty, 'hard')
                advanced = Problem(
                    title='Advanced',
                    slug='advanced',
                    statement='Advanced problem',
                    difficulty='advanced',
                    topic_id=1,
                )
                db.add(advanced)
                db.commit()
                self.assertEqual(db.get(Problem, advanced.id).difficulty, 'advanced')
        finally:
            engine.dispose()


if __name__ == '__main__':
    unittest.main()
