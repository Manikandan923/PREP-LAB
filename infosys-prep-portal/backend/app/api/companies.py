"""
Company Practice Portals API
Provides endpoints for company portals, categories, and problem listings.
All question counts and user progress come from the live database.
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, select
from ..db import get_db
from ..models.models import Company, CompanyProblem, Problem, Topic, Level, UserProblemProgress
from ..company_problem_bank import COMPANY_PROBLEMS
from .deps import optional_user

router = APIRouter(prefix='/companies', tags=['companies'])

# --------------------------------------------------------------------------- #
# Static company configuration (slug → metadata + category structure)
# Categories are configurable — recruitment patterns change each hiring cycle.
# --------------------------------------------------------------------------- #
COMPANIES = [
    {
        "slug": "infosys",
        "name": "Infosys",
        "icon": "🌱",
        "color": "#007cc3",
        "description": "Preparation for Infosys Systems Engineer, Digital Specialist Engineer, and Specialist Programmer recruitment tracks.",
        "disclaimer": "Practice problems are company-style; not claimed to be from actual assessments.",
        "categories": [
            {"slug": "dsa", "name": "Data Structures & Algorithms", "icon": "🧮"},
            {"slug": "programming-fundamentals", "name": "Programming Fundamentals", "icon": "💻"},
            {"slug": "problem-solving", "name": "Problem Solving & Complexity", "icon": "🧩"},
            {"slug": "sql-dbms", "name": "SQL & DBMS", "icon": "🗄️"},
            {"slug": "output-debugging", "name": "Output Prediction & Debugging", "icon": "🔍"},
            {"slug": "aptitude", "name": "Aptitude & Logical Reasoning", "icon": "🧠"},
            {"slug": "technical-interview", "name": "Technical Interview Prep", "icon": "🎯"},
        ],
        "tracks": [
            {"name": "SE Track", "level": "Beginner & Easy", "badge": "Core Assessment", "track": "se"},
            {"name": "DSE Track", "level": "Intermediate", "badge": "Advanced Coding", "track": "dse"},
            {"name": "SP Track", "level": "Advanced", "badge": "Elite Tier", "track": "sp"},
        ],
    },
    {
        "slug": "tcs",
        "name": "TCS",
        "icon": "🔷",
        "color": "#004990",
        "description": "TCS NQT preparation covering aptitude, verbal, programming logic, coding, DSA, SQL, and interview rounds.",
        "disclaimer": "Practice problems are company-style; not claimed to be from actual assessments.",
        "categories": [
            {"slug": "aptitude-reasoning", "name": "Numerical & Logical Aptitude", "icon": "🔢"},
            {"slug": "verbal", "name": "Verbal Ability", "icon": "📝"},
            {"slug": "programming-logic", "name": "Programming Logic", "icon": "💡"},
            {"slug": "coding", "name": "Coding Problems", "icon": "💻"},
            {"slug": "arrays-strings", "name": "Arrays & Strings", "icon": "📊"},
            {"slug": "searching-sorting", "name": "Searching & Sorting", "icon": "🔎"},
            {"slug": "dsa", "name": "Data Structures & Algorithms", "icon": "🧮"},
            {"slug": "sql-dbms", "name": "SQL & DBMS", "icon": "🗄️"},
            {"slug": "technical-interview", "name": "Technical Interview", "icon": "🎯"},
            {"slug": "hr-interview", "name": "HR Interview", "icon": "🤝"},
        ],
        "tracks": [
            {"name": "NQT Foundation", "level": "Beginner", "badge": "Cognitive", "track": "se"},
            {"name": "NQT Coding", "level": "Intermediate", "badge": "Technical", "track": "dse"},
            {"name": "Advanced Coding", "level": "Advanced", "badge": "Expert", "track": "sp"},
        ],
    },
    {
        "slug": "accenture",
        "name": "Accenture",
        "icon": "⚡",
        "color": "#a100ff",
        "description": "Accenture assessment preparation covering cognitive reasoning, verbal, pseudocode, coding, SQL, and communication.",
        "disclaimer": "Practice problems are company-style; not claimed to be from actual assessments.",
        "categories": [
            {"slug": "cognitive-technical", "name": "Cognitive & Technical Assessment", "icon": "🧠"},
            {"slug": "logical-reasoning", "name": "Logical & Analytical Reasoning", "icon": "🔗"},
            {"slug": "verbal", "name": "Verbal Ability", "icon": "📝"},
            {"slug": "pseudocode", "name": "Pseudocode & Programming Fundamentals", "icon": "💡"},
            {"slug": "coding", "name": "Coding Problems", "icon": "💻"},
            {"slug": "sql-dbms", "name": "SQL & Database Fundamentals", "icon": "🗄️"},
            {"slug": "communication", "name": "Communication & Interview Prep", "icon": "🗣️"},
        ],
        "tracks": [
            {"name": "Cognitive Track", "level": "Beginner", "badge": "Aptitude", "track": "se"},
            {"name": "Technical Track", "level": "Intermediate", "badge": "Coding", "track": "dse"},
            {"name": "Advanced Coding", "level": "Advanced", "badge": "Expert", "track": "sp"},
        ],
    },
    {
        "slug": "capgemini",
        "name": "Capgemini",
        "icon": "🔶",
        "color": "#0070ad",
        "description": "Capgemini assessment preparation with aptitude, reasoning, English, pseudocode, programming, coding, SQL, and interview prep.",
        "disclaimer": "Practice problems are company-style; not claimed to be from actual assessments.",
        "categories": [
            {"slug": "aptitude", "name": "Quantitative Aptitude", "icon": "🔢"},
            {"slug": "logical-reasoning", "name": "Logical Reasoning", "icon": "🔗"},
            {"slug": "english", "name": "English Communication", "icon": "📝"},
            {"slug": "pseudocode", "name": "Pseudocode", "icon": "💡"},
            {"slug": "programming-fundamentals", "name": "Programming Fundamentals", "icon": "💻"},
            {"slug": "coding", "name": "Coding Questions", "icon": "⌨️"},
            {"slug": "sql-dbms", "name": "SQL & DBMS", "icon": "🗄️"},
            {"slug": "technical-interview", "name": "Technical Interview Prep", "icon": "🎯"},
        ],
        "tracks": [
            {"name": "Aptitude Foundation", "level": "Beginner", "badge": "Core", "track": "se"},
            {"name": "Technical Coding", "level": "Intermediate", "badge": "Advanced", "track": "dse"},
            {"name": "Advanced Coding", "level": "Advanced", "badge": "Expert", "track": "sp"},
        ],
    },
    {
        "slug": "cognizant",
        "name": "Cognizant",
        "icon": "🔵",
        "color": "#1a94d2",
        "description": "Cognizant GenC and GenC Next assessment preparation covering aptitude, verbal, programming, coding, SQL, and interview rounds.",
        "disclaimer": "Practice problems are company-style; not claimed to be from actual assessments.",
        "categories": [
            {"slug": "aptitude-reasoning", "name": "Aptitude & Reasoning", "icon": "🧠"},
            {"slug": "verbal", "name": "Verbal Ability", "icon": "📝"},
            {"slug": "programming-fundamentals", "name": "Programming Fundamentals", "icon": "💡"},
            {"slug": "coding", "name": "Coding & Problem Solving", "icon": "💻"},
            {"slug": "sql-dbms", "name": "SQL & DBMS", "icon": "🗄️"},
            {"slug": "technical-interview", "name": "Technical Interview", "icon": "🎯"},
            {"slug": "hr-interview", "name": "HR Interview", "icon": "🤝"},
        ],
        "tracks": [
            {"name": "GenC Track", "level": "Beginner", "badge": "Foundation", "track": "se"},
            {"name": "GenC Next Track", "level": "Intermediate", "badge": "Advanced", "track": "dse"},
            {"name": "Advanced Coding", "level": "Advanced", "badge": "Expert", "track": "sp"},
        ],
    },
    {
        "slug": "wipro",
        "name": "Wipro",
        "icon": "🌀",
        "color": "#341f6e",
        "description": "Wipro NLTH / TalentNext preparation covering aptitude, reasoning, verbal, programming, coding, DSA, SQL, and interview prep.",
        "disclaimer": "Practice problems are company-style; not claimed to be from actual assessments.",
        "categories": [
            {"slug": "aptitude", "name": "Quantitative Aptitude", "icon": "🔢"},
            {"slug": "logical-reasoning", "name": "Logical Reasoning", "icon": "🔗"},
            {"slug": "verbal", "name": "Verbal Ability", "icon": "📝"},
            {"slug": "programming-fundamentals", "name": "Programming Fundamentals", "icon": "💡"},
            {"slug": "coding", "name": "Coding Problems", "icon": "💻"},
            {"slug": "dsa", "name": "Data Structures & Algorithms", "icon": "🧮"},
            {"slug": "sql-dbms", "name": "SQL & DBMS", "icon": "🗄️"},
            {"slug": "interview", "name": "Technical & HR Interview Prep", "icon": "🎯"},
        ],
        "tracks": [
            {"name": "Foundation Track", "level": "Beginner", "badge": "Core", "track": "se"},
            {"name": "Advanced Track", "level": "Intermediate", "badge": "Technical", "track": "dse"},
            {"name": "Advanced Coding", "level": "Advanced", "badge": "Expert", "track": "sp"},
        ],
    },
    {
        "slug": "general-coding",
        "name": "General Coding",
        "icon": "📚",
        "color": "#0f172a",
        "description": "Language-agnostic coding practice: Python, Java, C, C++, JavaScript, SQL, DSA patterns, and problem-solving — beginner to advanced.",
        "disclaimer": "General practice problems covering universal programming skills.",
        "categories": [
            {"slug": "python", "name": "Python", "icon": "🐍"},
            {"slug": "java", "name": "Java", "icon": "☕"},
            {"slug": "c-language", "name": "C Language", "icon": "©️"},
            {"slug": "cpp", "name": "C++", "icon": "⚡"},
            {"slug": "javascript", "name": "JavaScript", "icon": "🟨"},
            {"slug": "sql", "name": "SQL", "icon": "🗄️"},
            {"slug": "dsa", "name": "Data Structures & Algorithms", "icon": "🧮"},
            {"slug": "patterns", "name": "Problem-Solving Patterns", "icon": "🧩"},
            {"slug": "beginner-to-advanced", "name": "Beginner to Advanced", "icon": "📈"},
        ],
        "tracks": [
            {"name": "Beginner", "level": "Beginner", "badge": "Starter", "track": "se"},
            {"name": "Intermediate", "level": "Intermediate", "badge": "Core", "track": "dse"},
            {"name": "Advanced", "level": "Advanced", "badge": "Expert", "track": "sp"},
        ],
    },
]

QUESTION_SCOPE_NOTE = (
    "Questions are original company-style practice assigned to this portal. "
    "They are not verified questions from actual company assessments."
)

# Map company → which levels to pull from existing problem bank
COMPANY_LEVEL_MAP = {
    "infosys":       ["beginner", "easy", "intermediate", "advanced"],
    "tcs":           ["beginner", "easy", "intermediate", "advanced"],
    "accenture":     ["beginner", "easy", "intermediate", "advanced"],
    "capgemini":     ["beginner", "easy", "intermediate", "advanced"],
    "cognizant":     ["beginner", "easy", "intermediate", "advanced"],
    "wipro":         ["beginner", "easy", "intermediate", "advanced"],
    "general-coding": ["beginner", "easy", "intermediate", "advanced"],
}

COMPANY_CODING_CATEGORIES = {
    "infosys": ("dsa", "programming-fundamentals", "problem-solving"),
    "tcs": ("dsa", "coding", "arrays-strings", "searching-sorting", "programming-logic"),
    "accenture": ("coding", "pseudocode"),
    "capgemini": ("coding", "pseudocode", "programming-fundamentals"),
    "cognizant": ("coding", "programming-fundamentals"),
    "wipro": ("coding", "programming-fundamentals", "dsa"),
    "general-coding": ("dsa", "patterns", "beginner-to-advanced"),
}
DSA_TOPICS = {
    "binary-search", "graphs", "dynamic-programming", "trees", "stacks",
    "heaps", "linked-lists", "segment-trees", "binary-indexed-tree", "trie",
    "sorting-and-intervals",
}
TOPIC_CATEGORY_PREFERENCE = {
    "infosys": {
        "dsa": DSA_TOPICS,
        "programming-fundamentals": {"arrays", "strings", "math", "logic", "sets"},
        "problem-solving": {"hashing", "number-theory", "bit-manipulation", "two-pointers"},
    },
    "tcs": {
        "dsa": DSA_TOPICS,
        "arrays-strings": {"arrays", "strings"},
        "searching-sorting": {"binary-search", "sorting-and-intervals"},
        "programming-logic": {"math", "logic", "sets", "number-theory", "bit-manipulation"},
    },
    "general-coding": {
        "dsa": DSA_TOPICS,
        "patterns": {"hashing", "two-pointers", "sliding-window", "sorting-and-intervals"},
    },
    "accenture": {
        "cognitive-technical": {"math", "number-theory"},
        "logical-reasoning": {"bit-manipulation", "greedy"},
        "pseudocode": {"logic"},
    },
    "capgemini": {
        "aptitude": {"math"},
        "logical-reasoning": {"greedy"},
    },
    "wipro": {
        "dsa": DSA_TOPICS,
    },
}
TRACK_FOR_LEVEL = {
    "infosys": {"beginner": "se", "easy": "se", "intermediate": "dse", "advanced": "sp"},
    "tcs": {"beginner": "se", "easy": "se", "intermediate": "dse", "advanced": "sp"},
    "accenture": {"beginner": "se", "easy": "se", "intermediate": "dse", "advanced": "sp"},
    "capgemini": {"beginner": "se", "easy": "se", "intermediate": "dse", "advanced": "sp"},
    "cognizant": {"beginner": "se", "easy": "se", "intermediate": "dse", "advanced": "sp"},
    "wipro": {"beginner": "se", "easy": "se", "intermediate": "dse", "advanced": "sp"},
    "general-coding": {"beginner": "se", "easy": "se", "intermediate": "dse", "advanced": "sp"},
}
COMPANY_FOR_TOPIC = {
    "infosys": {
        "binary-search",
        "graphs", "segment-trees", "binary-indexed-tree", "trie",
    },
    "tcs": {"arrays"},
    "accenture": {
        "logic", "number-theory", "bit-manipulation", "heaps",
        "sets", "sorting-and-intervals",
    },
    "capgemini": {"greedy", "math"},
    "cognizant": {"strings", "linked-lists"},
    "wipro": {"two-pointers", "stacks", "trees", "dynamic-programming"},
}
COMPANY_PROBLEM_BY_SLUG = {
    problem["slug"]: problem for problem in COMPANY_PROBLEMS
}


def _category_for_problem(company: dict, topic: str) -> str | None:
    slug = company["slug"]
    available = {category["slug"] for category in company["categories"]}
    preferred = TOPIC_CATEGORY_PREFERENCE.get(slug, {})
    topic_slug = topic.lower().replace(" ", "-")
    for category_slug, topics in preferred.items():
        if category_slug in available and topic_slug in topics:
            return category_slug
    for category_slug in COMPANY_CODING_CATEGORIES[slug]:
        if category_slug in available:
            return category_slug
    return None


def sync_company_catalog(db: Session, *, refresh_problem_links: bool = False) -> None:
    """Create configured portals and map the existing coding practice problems."""
    if not refresh_problem_links and db.scalar(select(func.count(Company.id))) == len(COMPANIES):
        return
    company_rows = {}
    for definition in COMPANIES:
        company = db.scalar(select(Company).where(Company.slug == definition["slug"]))
        if company is None:
            company = Company(slug=definition["slug"])
            db.add(company)
        company.name = definition["name"]
        company.description = definition["description"]
        company.icon = definition["icon"]
        company.color = definition["color"]
        company.disclaimer = definition["disclaimer"]
        company.categories = definition["categories"]
        company.tracks = definition["tracks"]
        company.is_active = True
        company_rows[definition["slug"]] = company
    db.flush()

    if refresh_problem_links:
        for company in company_rows.values():
            db.query(CompanyProblem).filter(CompanyProblem.company_id == company.id).delete()
        db.flush()
    existing = {
        (row.company_id, row.problem_id)
        for row in db.scalars(select(CompanyProblem)).all()
    }
    problems = db.execute(
        select(Problem, Topic, Level)
        .join(Topic, Topic.id == Problem.topic_id)
        .join(Level, Level.id == Problem.level_id)
        .where(Problem.is_published.is_(True))
        .order_by(Problem.id)
    ).all()
    for definition in COMPANIES:
        company = company_rows[definition["slug"]]
        levels = set(COMPANY_LEVEL_MAP[definition["slug"]])
        track_for_level = TRACK_FOR_LEVEL[definition["slug"]]
        for problem, topic, level in problems:
            if level.slug not in levels:
                continue
            special_problem = COMPANY_PROBLEM_BY_SLUG.get(problem.slug)
            if special_problem:
                if special_problem["company"] != definition["slug"]:
                    continue
                category_slug = special_problem["category"]
            else:
                topic_slug = topic.name.lower().replace(" ", "-")
                owner = next(
                    (company_slug for company_slug, topics in COMPANY_FOR_TOPIC.items() if topic_slug in topics),
                    None,
                )
                if owner is not None and owner != definition["slug"]:
                    continue
                if definition["slug"] == "general-coding":
                    category_slug = _category_for_problem(definition, topic.name)
                elif owner == definition["slug"]:
                    category_slug = _category_for_problem(definition, topic.name)
                else:
                    continue
            track_slug = (
                special_problem["track"]
                if special_problem
                else track_for_level.get(level.slug)
            )
            if category_slug is None or track_slug is None:
                continue
            if (company.id, problem.id) in existing:
                continue
            db.add(CompanyProblem(
                company_id=company.id,
                problem_id=problem.id,
                category_slug=category_slug,
                track_slug=track_slug,
            ))
    db.flush()


def _company_stats(slug: str, db: Session, user_id: int | None = None) -> dict:
    company = db.scalar(select(Company).where(Company.slug == slug, Company.is_active.is_(True)))
    if company is None:
        return {
            "total_problems": 0,
            "solved_problems": 0,
            "progress_pct": 0,
            "difficulty_counts": {"easy": 0, "medium": 0, "hard": 0, "advanced": 0},
        }
    difficulty_counts = dict(
        db.execute(
            select(Problem.difficulty, func.count(CompanyProblem.id))
            .join(CompanyProblem, CompanyProblem.problem_id == Problem.id)
            .where(CompanyProblem.company_id == company.id, Problem.is_published.is_(True))
            .group_by(Problem.difficulty)
        ).all()
    )
    total = sum(difficulty_counts.values())
    solved = 0
    if user_id is not None:
        solved = db.scalar(
            select(func.count(UserProblemProgress.id))
            .join(CompanyProblem, CompanyProblem.problem_id == UserProblemProgress.problem_id)
            .where(UserProblemProgress.user_id == user_id, UserProblemProgress.solved.is_(True))
            .where(CompanyProblem.company_id == company.id)
            .where(CompanyProblem.problem_id.in_(select(Problem.id).where(Problem.is_published.is_(True))))
        ) or 0
    return {
        "total_problems": total,
        "solved_problems": solved,
        "progress_pct": round(solved / total * 100) if total else 0,
        "difficulty_counts": {
            "easy": difficulty_counts.get("easy", 0),
            "medium": difficulty_counts.get("medium", 0),
            "hard": difficulty_counts.get("hard", 0),
            "advanced": difficulty_counts.get("advanced", 0),
        },
    }


# --------------------------------------------------------------------------- #
# Endpoints
# --------------------------------------------------------------------------- #

@router.get("")
def list_companies(db: Session = Depends(get_db), user=Depends(optional_user)):
    """Return configured portals with database-backed problems and progress."""
    sync_company_catalog(db)
    db.commit()
    result = []
    for company in db.scalars(select(Company).where(Company.is_active.is_(True)).order_by(Company.name)).all():
        slug = company.slug
        stats = _company_stats(slug, db, user.id if user else None)
        result.append({
            "slug": company.slug,
            "name": company.name,
            "icon": company.icon,
            "color": company.color,
            "description": company.description,
            "disclaimer": company.disclaimer,
            "categories": company.categories,
            "tracks": company.tracks,
            **stats,
            "question_scope": QUESTION_SCOPE_NOTE,
        })
    return result


@router.get("/{slug}")
def get_company(slug: str, db: Session = Depends(get_db), user=Depends(optional_user)):
    """Return metadata for a single company portal."""
    sync_company_catalog(db)
    db.commit()
    company = db.scalar(select(Company).where(Company.slug == slug, Company.is_active.is_(True)))
    if company is None:
        raise HTTPException(404, f"Company portal '{slug}' not found")

    topics = db.scalars(
        select(Topic.name)
        .join(Problem, Problem.topic_id == Topic.id)
        .join(CompanyProblem, CompanyProblem.problem_id == Problem.id)
        .where(CompanyProblem.company_id == company.id, Problem.is_published.is_(True))
        .distinct()
        .order_by(Topic.name)
    ).all()

    return {
        "slug": company.slug,
        "name": company.name,
        "icon": company.icon,
        "color": company.color,
        "description": company.description,
        "disclaimer": company.disclaimer,
        "categories": company.categories,
        "tracks": company.tracks,
        **_company_stats(slug, db, user.id if user else None),
        "topics": topics,
        "question_categories": sorted(set(db.scalars(
            select(CompanyProblem.category_slug)
            .where(CompanyProblem.company_id == company.id)
            .distinct()
        ).all())),
        "question_scope": QUESTION_SCOPE_NOTE,
    }


@router.get("/{slug}/problems")
def list_company_problems(
    slug: str,
    difficulty: str | None = Query(default=None, pattern="^(easy|medium|hard|advanced)$"),
    search: str | None = None,
    topic: str | None = None,
    category: str | None = None,
    status: str | None = Query(default=None, pattern="^(all|attempted|solved|unsolved)$"),
    track: str | None = Query(default=None, pattern="^(se|dse|sp)$"),
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    user=Depends(optional_user),
):
    """Return paginated problem list for a company portal."""
    sync_company_catalog(db)
    db.commit()
    company = db.scalar(select(Company).where(Company.slug == slug, Company.is_active.is_(True)))
    if company is None:
        raise HTTPException(404, f"Company portal '{slug}' not found")
    if status in {"attempted", "solved", "unsolved"} and user is None:
        raise HTTPException(401, "Log in to filter questions by your practice progress")

    query = (
        select(Problem, Topic, Level, CompanyProblem.category_slug, CompanyProblem.track_slug)
        .join(CompanyProblem, CompanyProblem.problem_id == Problem.id)
        .join(Topic, Problem.topic_id == Topic.id)
        .outerjoin(Level, Problem.level_id == Level.id)
        .where(Problem.is_published.is_(True), CompanyProblem.company_id == company.id)
    )
    if difficulty:
        query = query.where(Problem.difficulty == difficulty)
    if search:
        s = f"%{search.lower()}%"
        query = query.where(
            Problem.title.ilike(s) | Topic.name.ilike(s) | Problem.pattern.ilike(s)
        )
    if topic:
        query = query.where(Topic.name == topic)
    if category:
        query = query.where(CompanyProblem.category_slug == category)
    if track:
        query = query.where(CompanyProblem.track_slug == track)
    if status in {"attempted", "solved", "unsolved"}:
        query = query.outerjoin(
            UserProblemProgress,
            (UserProblemProgress.problem_id == Problem.id)
            & (UserProblemProgress.user_id == user.id),
        )
        if status == "attempted":
            query = query.where(UserProblemProgress.attempts > 0)
        elif status == "solved":
            query = query.where(UserProblemProgress.solved.is_(True))
        else:
            query = query.where(
                (UserProblemProgress.id.is_(None))
                | (UserProblemProgress.solved.is_(False))
            )

    rows = db.execute(query.order_by(Problem.id).limit(limit).offset(offset)).all()

    count_query = (
        select(func.count(CompanyProblem.id))
        .join(Problem, Problem.id == CompanyProblem.problem_id)
        .join(Topic, Topic.id == Problem.topic_id)
        .where(CompanyProblem.company_id == company.id, Problem.is_published.is_(True))
    )
    if difficulty:
        count_query = count_query.where(Problem.difficulty == difficulty)
    if search:
        search_pattern = f"%{search.lower()}%"
        count_query = count_query.where(
            Problem.title.ilike(search_pattern)
            | Topic.name.ilike(search_pattern)
            | Problem.pattern.ilike(search_pattern)
        )
    if topic:
        count_query = count_query.where(Topic.name == topic)
    if category:
        count_query = count_query.where(CompanyProblem.category_slug == category)
    if track:
        count_query = count_query.where(CompanyProblem.track_slug == track)
    if status in {"attempted", "solved", "unsolved"}:
        count_query = count_query.outerjoin(
            UserProblemProgress,
            (UserProblemProgress.problem_id == Problem.id)
            & (UserProblemProgress.user_id == user.id),
        )
        if status == "attempted":
            count_query = count_query.where(UserProblemProgress.attempts > 0)
        elif status == "solved":
            count_query = count_query.where(UserProblemProgress.solved.is_(True))
        else:
            count_query = count_query.where(
                (UserProblemProgress.id.is_(None)) | (UserProblemProgress.solved.is_(False))
            )
    total_count = db.scalar(count_query) or 0

    progress_map: dict = {}
    if rows and user is not None:
        progress_rows = db.scalars(
            select(UserProblemProgress).where(
                UserProblemProgress.user_id == user.id,
                UserProblemProgress.problem_id.in_([p.id for p, _, _, _, _ in rows]),
            )
        ).all()
        progress_map = {r.problem_id: r for r in progress_rows}

    problems = [
        {
            "id": p.id,
            "title": p.title,
            "slug": p.slug,
            "difficulty": p.difficulty,
            "topic": t.name,
            "pattern": p.pattern,
            "level": l.slug if l else None,
            "time_limit_ms": p.time_limit_ms,
            "is_solved": bool(progress_map[p.id].solved) if p.id in progress_map else False,
            "attempts": progress_map[p.id].attempts if p.id in progress_map else 0,
            "is_attempted": bool(progress_map[p.id].attempts) if p.id in progress_map else False,
            "source_type": "Company-Style Practice",
            "category_slug": category_slug,
            "track_slug": track_slug,
        }
        for p, t, l, category_slug, track_slug in rows
    ]

    return {
        "total": total_count,
        "offset": offset,
        "limit": limit,
        "problems": problems,
    }
