"""Validate and import the JSON coding/interview bank into MySQL."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from sqlalchemy import func, inspect, select
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session

from .db import Base, SessionLocal, engine
from .company_problem_bank import COMPANY_PROBLEMS
from .models import CompanyProblem, Hint, InterviewQuestion, Language, Level, Problem, Round, TestCase, Topic
from .api.companies import COMPANIES, sync_company_catalog

BANK_PATH = Path(__file__).resolve().parents[2] / 'database' / 'problem_bank.json'
LEVEL_COUNTS = {'beginner': 20, 'easy': 25, 'intermediate': 30, 'advanced': 25}
INTERVIEW_COUNTS = {'technical': 40, 'project': 20, 'hr': 20, 'managerial': 10}
LANGUAGES = [
    ('python', 'Python 3', 'python'),
    ('java', 'Java', 'java'),
    ('cpp', 'C++', 'cpp'),
    ('javascript', 'JavaScript', 'javascript'),
    ('c', 'C', 'c'),
]


def validate_bank(bank: dict[str, Any], strict_counts: bool = True) -> None:
    problems = bank.get('coding_problems', [])
    questions = bank.get('interview_questions', [])
    observed = {level: sum(item.get('level') == level for item in problems) for level in LEVEL_COUNTS}
    question_counts = {category: sum(item.get('category') == category for item in questions) for category in INTERVIEW_COUNTS}
    errors: list[str] = []
    for index, problem in enumerate(problems):
        required = {
            'slug', 'title', 'level', 'topic', 'difficulty', 'pattern', 'statement', 'input_format',
            'output_format', 'constraints', 'constraints_rationale', 'visible_tests', 'hidden_tests',
            'hints', 'core_concept', 'expected_approach', 'brute_force_approach',
            'optimized_approach', 'time_complexity', 'space_complexity', 'common_mistake',
            'edge_cases', 'solutions',
        }
        missing = required - problem.keys()
        if missing:
            errors.append(f"problem[{index}] missing {', '.join(sorted(missing))}")
            continue
        if len(problem['visible_tests']) < 3:
            errors.append(f"{problem['slug']}: requires at least 3 visible tests")
        if len(problem['hidden_tests']) < 10:
            errors.append(f"{problem['slug']}: requires at least 10 hidden tests")
        if len(problem['hints']) != 3:
            errors.append(f"{problem['slug']}: requires exactly 3 progressive hints")
        missing_languages = {'python', 'java', 'cpp', 'javascript'} - problem['solutions'].keys()
        if missing_languages:
            errors.append(f"{problem['slug']}: missing solutions for {', '.join(sorted(missing_languages))}")
    if strict_counts and observed != LEVEL_COUNTS:
        errors.append(f'Round-1 counts are {observed}; required {LEVEL_COUNTS}')
    if strict_counts and question_counts != INTERVIEW_COUNTS:
        errors.append(f'Interview counts are {question_counts}; required {INTERVIEW_COUNTS}')
    if errors:
        raise ValueError('\n'.join(errors))


def _get_or_create_round(db: Session, slug: str, name: str, sequence: int) -> Round:
    row = db.scalar(select(Round).where(Round.slug == slug))
    if row is None:
        row = Round(slug=slug, name=name, sequence=sequence)
        db.add(row)
        db.flush()
    return row


def _get_or_create_level(db: Session, round_id: int, slug: str, name: str, sequence: int) -> Level:
    row = db.scalar(select(Level).where(Level.round_id == round_id, Level.slug == slug))
    if row is None:
        row = Level(round_id=round_id, slug=slug, name=name, sequence=sequence)
        db.add(row)
        db.flush()
    return row


def ensure_advanced_problem_difficulty_sqlite(target_engine: Engine = engine) -> None:
    if target_engine.dialect.name != 'sqlite':
        return

    with target_engine.connect() as connection:
        table_sql = connection.exec_driver_sql(
            "SELECT sql FROM sqlite_master WHERE type='table' AND name='problems'"
        ).scalar_one_or_none()
        if (
            table_sql is None
            or "'advanced'" in table_sql
            or 'CHECK' not in table_sql.upper()
        ):
            return

        connection.exec_driver_sql('PRAGMA foreign_keys=OFF')
        connection.commit()
        connection.exec_driver_sql('PRAGMA legacy_alter_table=ON')
        connection.commit()
        try:
            connection.exec_driver_sql(
                'ALTER TABLE problems RENAME TO problems_legacy_difficulty'
            )
            connection.commit()
            Problem.__table__.create(connection, checkfirst=False)
            connection.commit()

            old_columns = {
                column['name']
                for column in inspect(connection).get_columns('problems_legacy_difficulty')
            }
            shared_columns = [
                column.name for column in Problem.__table__.columns
                if column.name in old_columns
            ]
            column_list = ', '.join(f'"{name}"' for name in shared_columns)
            connection.exec_driver_sql(
                f'INSERT INTO problems ({column_list}) '
                f'SELECT {column_list} FROM problems_legacy_difficulty'
            )
            connection.commit()
            connection.exec_driver_sql('DROP TABLE problems_legacy_difficulty')
            connection.commit()
        finally:
            connection.rollback()
            connection.exec_driver_sql('PRAGMA legacy_alter_table=OFF')
            connection.exec_driver_sql('PRAGMA foreign_keys=ON')
            connection.commit()

        violations = connection.exec_driver_sql('PRAGMA foreign_key_check').all()
        if violations:
            raise RuntimeError(
                f'Foreign key violations detected after problem difficulty migration: {violations[:5]}'
            )


def validate_company_problem_bank() -> None:
    company_by_slug = {company['slug']: company for company in COMPANIES}
    seen_slugs: set[str] = set()
    errors: list[str] = []
    for record in COMPANY_PROBLEMS:
        slug = record.get('slug', '<missing slug>')
        company_slug = record.get('company')
        company = company_by_slug.get(company_slug)
        if company is None:
            errors.append(f'{slug}: unknown company {company_slug!r}')
            continue
        if slug in seen_slugs:
            errors.append(f'{slug}: duplicate problem slug')
        seen_slugs.add(slug)
        if record.get('category') not in {category['slug'] for category in company['categories']}:
            errors.append(f'{slug}: invalid category for {company_slug}')
        expected_track = {
            'easy': 'se',
            'medium': 'dse',
            'hard': 'dse',
            'advanced': 'sp',
        }.get(record.get('difficulty'))
        if expected_track is None:
            errors.append(f'{slug}: unsupported difficulty {record.get("difficulty")!r}')
        elif record.get('track') != expected_track:
            errors.append(f'{slug}: difficulty {record["difficulty"]} requires track {expected_track}')
        required_fields = {
            'title', 'topic', 'pattern', 'statement', 'input_format', 'output_format',
            'constraints', 'sample_input', 'sample_output', 'solution', 'tests', 'hints',
        }
        missing_fields = required_fields - record.keys()
        if missing_fields:
            errors.append(f'{slug}: missing fields {", ".join(sorted(missing_fields))}')
        if len(record.get('tests', [])) < 3:
            errors.append(f'{slug}: requires at least three test cases')
        if len(record.get('hints', [])) != 3:
            errors.append(f'{slug}: requires exactly three hints')

    required_per_difficulty = {'easy': 25, 'medium': 25, 'hard': 25, 'advanced': 25}
    for company_slug in company_by_slug:
        company_problems = [
            record for record in COMPANY_PROBLEMS
            if record.get('company') == company_slug
        ]
        for difficulty, minimum in required_per_difficulty.items():
            observed = sum(record.get('difficulty') == difficulty for record in company_problems)
            if observed < minimum:
                errors.append(
                    f'{company_slug}: {difficulty} has {observed} authored problems; requires at least {minimum}'
                )
    if errors:
        raise ValueError('Invalid company problem bank:\n' + '\n'.join(errors))


def _seed_company_problems(db: Session, assessment: Round, levels: dict[str, Level]) -> None:
    for record in COMPANY_PROBLEMS:
        level_slug = {'se': 'easy', 'dse': 'intermediate', 'sp': 'advanced'}[record['track']]
        topic_name = record['topic'].replace('-', ' ').title()
        topic = db.scalar(select(Topic).where(Topic.name == topic_name))
        if topic is None:
            topic = Topic(
                name=topic_name,
                category='round1',
                round_id=assessment.id,
                level_id=levels[level_slug].id,
            )
            db.add(topic)
            db.flush()

        problem = db.scalar(select(Problem).where(Problem.slug == record['slug']))
        if problem is None:
            problem = Problem(
                slug=record['slug'],
                title=record['title'],
                statement=record['statement'],
                difficulty=record['difficulty'],
                topic_id=topic.id,
            )
            db.add(problem)
        topic.round_id = assessment.id
        topic.level_id = levels[level_slug].id
        problem.title = record['title']
        problem.statement = record['statement']
        problem.input_format = record['input_format']
        problem.output_format = record['output_format']
        problem.constraints_text = '\n'.join(record['constraints'])
        problem.difficulty = record['difficulty']
        problem.topic_id = topic.id
        problem.round_id = assessment.id
        problem.level_id = levels[level_slug].id
        problem.pattern = record['pattern']
        problem.explanation = record['hints'][2]
        problem.core_concept = record['pattern']
        problem.expected_approach = record['hints'][2]
        problem.optimized_approach = record['hints'][2]
        problem.time_complexity = record['complexity']
        problem.space_complexity = record.get('space_complexity', '')
        problem.memory_limit_mb = 256
        problem.time_limit_ms = 2000
        problem.sample_input = record['sample_input']
        problem.sample_output = record['sample_output']
        problem.solution_python = record['solution']
        problem.starter_python = (
            'import sys\n\n'
            'def solve():\n'
            '    data = sys.stdin.buffer.read().split()\n'
            '    # Parse the input and implement the requested algorithm.\n\n'
            "if __name__ == '__main__':\n"
            '    solve()\n'
        )
        problem.starter_java = 'public class Main {\n    public static void main(String[] args) {\n        // Implement the solution.\n    }\n}\n'
        problem.starter_javascript = '// Read input from stdin and print the result.\n'
        problem.starter_c = '#include <stdio.h>\nint main(void) {\n    return 0;\n}\n'
        problem.starter_cpp = '#include <iostream>\nint main() {\n    return 0;\n}\n'
        db.flush()

        for hint in db.scalars(select(Hint).where(Hint.problem_id == problem.id)).all():
            db.delete(hint)
        for level, text in enumerate(record['hints'], 1):
            db.add(Hint(problem_id=problem.id, level=level, hint_text=text))
        for case in db.scalars(select(TestCase).where(TestCase.problem_id == problem.id)).all():
            db.delete(case)
        for input_data, expected_output, is_hidden in record['tests']:
            db.add(TestCase(
                problem_id=problem.id,
                input_data=input_data,
                expected_output=expected_output,
                is_hidden=is_hidden,
                case_type='hidden' if is_hidden else 'visible',
                weight=1,
            ))


def seed_bank(db: Session, bank: dict[str, Any]) -> dict[str, int]:
    validate_company_problem_bank()
    assessment = _get_or_create_round(db, 'round-1', 'Round 1 - Online Assessment', 1)
    _get_or_create_round(db, 'round-2', 'Round 2 - Interview', 2)
    level_names = {
        'beginner': 'Level 1 - Beginner', 'easy': 'Level 2 - Easy',
        'intermediate': 'Level 3 - Intermediate', 'advanced': 'Level 4 - Advanced',
    }
    levels = {
        slug: _get_or_create_level(db, assessment.id, slug, name, sequence)
        for sequence, (slug, name) in enumerate(level_names.items(), 1)
    }
    for slug, display_name, executor_key in LANGUAGES:
        language = db.scalar(select(Language).where(Language.slug == slug))
        if language is None:
            db.add(Language(slug=slug, display_name=display_name, enabled=True, executor_key=executor_key))

    for record in bank['coding_problems']:
        level = levels[record['level']]
        topic_name = record['topic'].replace('-', ' ').title()
        topic = db.scalar(select(Topic).where(Topic.name == topic_name))
        if topic is None:
            topic = Topic(name=topic_name, category='round1', round_id=assessment.id, level_id=level.id)
            db.add(topic)
            db.flush()
        else:
            topic.round_id = assessment.id
            topic.level_id = level.id

        problem = db.scalar(select(Problem).where(Problem.slug == record['slug']))
        if problem is None:
            problem = Problem(slug=record['slug'], title=record['title'], statement=record['statement'], difficulty=record['difficulty'], topic_id=topic.id)
            db.add(problem)
        problem.title = record['title']
        problem.statement = record['statement']
        problem.input_format = record['input_format']
        problem.output_format = record['output_format']
        problem.constraints_text = '\n'.join(record['constraints'])
        problem.difficulty = record['difficulty']
        problem.topic_id = topic.id
        problem.round_id = assessment.id
        problem.level_id = level.id
        problem.pattern = record['pattern']
        problem.core_concept = record['core_concept']
        problem.common_mistake = record['common_mistake']
        problem.edge_cases = '\n'.join(record['edge_cases'])
        problem.expected_approach = record['expected_approach']
        problem.brute_force_approach = record['brute_force_approach']
        problem.optimized_approach = record['optimized_approach']
        problem.constraints_rationale = record['constraints_rationale']
        problem.time_complexity = record['time_complexity']
        problem.space_complexity = record['space_complexity']
        problem.time_limit_ms = record['time_limit_ms']
        problem.memory_limit_mb = record['memory_limit_mb']
        problem.sample_input = record['sample_input']
        problem.sample_output = record['sample_output']
        problem.explanation = record['optimized_approach']
        for language in ('python', 'java', 'cpp', 'javascript'):
            setattr(problem, f'solution_{language}', record['solutions'][language])
            setattr(problem, f'starter_{language}', f'// Implement the solution for {record["title"]}.')
        problem.starter_c = (
            f'/* Implement the solution for {record["title"]}. */\n'
            '#include <stdio.h>\n\n'
            'int main(void) {\n'
            '    /* Read input, solve the problem, and print the result. */\n'
            '    return 0;\n'
            '}\n'
        )
        if record['solutions'].get('python'):
            problem.starter_python = 'import sys\n\ndef solve():\n    data = sys.stdin.read().split()\n    # Parse the input and implement the requested algorithm.\n\nif __name__ == "__main__":\n    solve()\n'

        db.flush()
        for hint_record in db.scalars(select(Hint).where(Hint.problem_id == problem.id)).all():
            db.delete(hint_record)
        for index, hint_text in enumerate(record['hints'], 1):
            db.add(Hint(problem_id=problem.id, level=index, hint_text=hint_text))
        for case in db.scalars(select(TestCase).where(TestCase.problem_id == problem.id)).all():
            db.delete(case)
        for case in record['visible_tests']:
            db.add(TestCase(problem_id=problem.id, input_data=case['input'], expected_output=case['output'], is_hidden=False, case_type='visible', weight=1))
        for case in record['hidden_tests']:
            db.add(TestCase(problem_id=problem.id, input_data=case['input'], expected_output=case['output'], is_hidden=True, case_type='hidden', weight=1))

    for record in bank['interview_questions']:
        category = record['category']
        question_text = record['question']
        question = db.scalar(select(InterviewQuestion).where(InterviewQuestion.question == question_text))
        if question is None:
            question = InterviewQuestion(round=category, question=question_text)
            db.add(question)
        question.round = category
        question.category = record.get('topic')
        question.ideal_answer = record.get('ideal_answer')
        question.difficulty = record.get('difficulty', 'medium')
    _seed_company_problems(db, assessment, levels)
    sync_company_catalog(db, refresh_problem_links=True)
    db.flush()
    return {
        'coding_problems': len(bank['coding_problems']),
        'interview_questions': len(bank['interview_questions']),
        'companies': len(COMPANIES),
        'company_style_problems': len(COMPANY_PROBLEMS),
        'company_problem_links': db.scalar(select(func.count()).select_from(CompanyProblem)) or 0,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--allow-incomplete', action='store_true', help='Import a partial bank for development; strict count validation is otherwise enforced.')
    parser.add_argument('--bank', type=Path, default=BANK_PATH)
    args = parser.parse_args()
    bank = json.loads(args.bank.read_text(encoding='utf-8'))
    validate_bank(bank, strict_counts=not args.allow_incomplete)
    if engine.dialect.name in {'sqlite', 'postgresql'}:
        Base.metadata.create_all(bind=engine)
    if engine.dialect.name == 'sqlite':
        ensure_advanced_problem_difficulty_sqlite()
    with SessionLocal() as db, db.begin():
        counts = seed_bank(db, bank)
    print(f"Seeded {counts['coding_problems']} coding problems and {counts['interview_questions']} interview questions.")


if __name__ == '__main__':
    main()
