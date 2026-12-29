from sqlalchemy import String, Text, Boolean, Integer, BigInteger, ForeignKey, Enum, Float, JSON, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from ..db import Base

ID_TYPE = BigInteger().with_variant(Integer, 'sqlite')

class User(Base):
    __tablename__='users'
    id: Mapped[int] = mapped_column(ID_TYPE, primary_key=True)
    name: Mapped[str] = mapped_column(String(120))
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(Enum('student','admin'), default='student')

class UserProfile(Base):
    __tablename__='user_profiles'
    user_id: Mapped[int] = mapped_column(ID_TYPE, ForeignKey('users.id', ondelete='CASCADE'), primary_key=True)
    headline: Mapped[str | None] = mapped_column(String(180))
    avatar_url: Mapped[str | None] = mapped_column(String(500))
    phone: Mapped[str | None] = mapped_column(String(40))
    location: Mapped[str | None] = mapped_column(String(160))
    education: Mapped[list] = mapped_column(JSON, default=list)
    career: Mapped[str | None] = mapped_column(Text)
    technical_skills: Mapped[list] = mapped_column(JSON, default=list)
    learning_goals: Mapped[list] = mapped_column(JSON, default=list)
    preparation_tracks: Mapped[list] = mapped_column(JSON, default=list)
    preferences: Mapped[dict] = mapped_column(JSON, default=dict)

class UserResume(Base):
    __tablename__='user_resumes'
    id: Mapped[int] = mapped_column(ID_TYPE, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id', ondelete='CASCADE'), index=True)
    resume_title: Mapped[str] = mapped_column(String(160), default='My Resume')
    template_name: Mapped[str] = mapped_column(String(40), default='ats')
    resume_content: Mapped[dict] = mapped_column(JSON)
    section_order: Mapped[list] = mapped_column(JSON)
    __table_args__ = (UniqueConstraint('user_id'),)

class Round(Base):
    __tablename__='rounds'
    id: Mapped[int] = mapped_column(ID_TYPE, primary_key=True)
    slug: Mapped[str] = mapped_column(String(40), unique=True)
    name: Mapped[str] = mapped_column(String(120))
    sequence: Mapped[int] = mapped_column(Integer, unique=True)

class Level(Base):
    __tablename__='levels'
    id: Mapped[int] = mapped_column(ID_TYPE, primary_key=True)
    round_id: Mapped[int] = mapped_column(ForeignKey('rounds.id', ondelete='CASCADE'))
    slug: Mapped[str] = mapped_column(String(40))
    name: Mapped[str] = mapped_column(String(100))
    sequence: Mapped[int] = mapped_column(Integer)
    __table_args__ = (UniqueConstraint('round_id', 'slug'), UniqueConstraint('round_id', 'sequence'))

class Topic(Base):
    __tablename__='topics'
    id: Mapped[int] = mapped_column(ID_TYPE, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)
    category: Mapped[str] = mapped_column(String(50))
    round_id: Mapped[int | None] = mapped_column(ForeignKey('rounds.id'))
    level_id: Mapped[int | None] = mapped_column(ForeignKey('levels.id'))

class Problem(Base):
    __tablename__='problems'
    id: Mapped[int] = mapped_column(ID_TYPE, primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    slug: Mapped[str] = mapped_column(String(220), unique=True)
    statement: Mapped[str] = mapped_column(Text)
    input_format: Mapped[str | None] = mapped_column(Text)
    output_format: Mapped[str | None] = mapped_column(Text)
    constraints_text: Mapped[str | None] = mapped_column(Text)
    difficulty: Mapped[str] = mapped_column(Enum('easy','medium','hard','advanced'))
    topic_id: Mapped[int] = mapped_column(ForeignKey('topics.id'))
    round_id: Mapped[int | None] = mapped_column(ForeignKey('rounds.id'))
    level_id: Mapped[int | None] = mapped_column(ForeignKey('levels.id'))
    explanation: Mapped[str | None] = mapped_column(Text)
    core_concept: Mapped[str | None] = mapped_column(Text)
    pattern: Mapped[str | None] = mapped_column(String(120))
    common_mistake: Mapped[str | None] = mapped_column(Text)
    edge_cases: Mapped[str | None] = mapped_column(Text)
    expected_approach: Mapped[str | None] = mapped_column(Text)
    brute_force_approach: Mapped[str | None] = mapped_column(Text)
    optimized_approach: Mapped[str | None] = mapped_column(Text)
    constraints_rationale: Mapped[str | None] = mapped_column(Text)
    time_complexity: Mapped[str | None] = mapped_column(String(80))
    space_complexity: Mapped[str | None] = mapped_column(String(80))
    time_limit_ms: Mapped[int] = mapped_column(Integer, default=1000)
    memory_limit_mb: Mapped[int] = mapped_column(Integer, default=256)
    sample_input: Mapped[str | None] = mapped_column(Text)
    sample_output: Mapped[str | None] = mapped_column(Text)
    starter_python: Mapped[str | None] = mapped_column(Text)
    starter_java: Mapped[str | None] = mapped_column(Text)
    starter_cpp: Mapped[str | None] = mapped_column(Text)
    starter_c: Mapped[str | None] = mapped_column(Text)
    starter_javascript: Mapped[str | None] = mapped_column(Text)
    solution_python: Mapped[str | None] = mapped_column(Text)
    solution_java: Mapped[str | None] = mapped_column(Text)
    solution_cpp: Mapped[str | None] = mapped_column(Text)
    solution_javascript: Mapped[str | None] = mapped_column(Text)
    is_published: Mapped[bool] = mapped_column(Boolean, default=True)
    topic: Mapped['Topic'] = relationship()

class Company(Base):
    __tablename__ = 'companies'
    id: Mapped[int] = mapped_column(ID_TYPE, primary_key=True)
    slug: Mapped[str] = mapped_column(String(80), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(120))
    description: Mapped[str] = mapped_column(Text)
    icon: Mapped[str] = mapped_column(String(40))
    color: Mapped[str] = mapped_column(String(20))
    disclaimer: Mapped[str] = mapped_column(Text)
    categories: Mapped[list] = mapped_column(JSON, default=list)
    tracks: Mapped[list] = mapped_column(JSON, default=list)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

class CompanyProblem(Base):
    __tablename__ = 'company_problems'
    id: Mapped[int] = mapped_column(ID_TYPE, primary_key=True)
    company_id: Mapped[int] = mapped_column(ForeignKey('companies.id', ondelete='CASCADE'), index=True)
    problem_id: Mapped[int] = mapped_column(ForeignKey('problems.id', ondelete='CASCADE'), index=True)
    category_slug: Mapped[str] = mapped_column(String(80))
    track_slug: Mapped[str] = mapped_column(String(40))
    __table_args__ = (
        UniqueConstraint('company_id', 'problem_id'),
    )

class Hint(Base):
    __tablename__='hints'
    id: Mapped[int] = mapped_column(ID_TYPE, primary_key=True)
    problem_id: Mapped[int] = mapped_column(ForeignKey('problems.id', ondelete='CASCADE'))
    level: Mapped[int] = mapped_column(Integer)
    hint_text: Mapped[str] = mapped_column(Text)

class TestCase(Base):
    __tablename__='test_cases'
    id: Mapped[int] = mapped_column(ID_TYPE, primary_key=True)
    problem_id: Mapped[int] = mapped_column(ForeignKey('problems.id', ondelete='CASCADE'))
    input_data: Mapped[str] = mapped_column(Text)
    expected_output: Mapped[str] = mapped_column(Text)
    is_hidden: Mapped[bool] = mapped_column(Boolean, default=True)
    case_type: Mapped[str] = mapped_column(Enum('sample','visible','hidden','edge'), default='hidden')
    weight: Mapped[int] = mapped_column(Integer, default=1)

class Language(Base):
    __tablename__='languages'
    id: Mapped[int] = mapped_column(ID_TYPE, primary_key=True)
    slug: Mapped[str] = mapped_column(String(30), unique=True)
    display_name: Mapped[str] = mapped_column(String(60))
    enabled: Mapped[bool] = mapped_column(Boolean, default=True)
    executor_key: Mapped[str] = mapped_column(String(60))

class Submission(Base):
    __tablename__='submissions'
    id: Mapped[int] = mapped_column(ID_TYPE, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    problem_id: Mapped[int] = mapped_column(ForeignKey('problems.id'))
    language: Mapped[str] = mapped_column(String(30))
    source_code: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(Enum('queued','running','accepted','wrong_answer','compile_error','runtime_error','timeout','system_error'), default='queued')
    passed_count: Mapped[int] = mapped_column(Integer, default=0)
    total_count: Mapped[int] = mapped_column(Integer, default=0)
    hidden_total: Mapped[int] = mapped_column(Integer, default=0)
    hidden_passed: Mapped[int] = mapped_column(Integer, default=0)
    failure_category: Mapped[str | None] = mapped_column(String(40))
    hints_used: Mapped[int] = mapped_column(Integer, default=0)
    time_taken_seconds: Mapped[int] = mapped_column(Integer, default=0)
    execution_ms: Mapped[int | None] = mapped_column(Integer)
    memory_kb: Mapped[int | None] = mapped_column(Integer)

class SubmissionResult(Base):
    __tablename__='submission_results'
    id: Mapped[int] = mapped_column(ID_TYPE, primary_key=True)
    submission_id: Mapped[int] = mapped_column(ForeignKey('submissions.id', ondelete='CASCADE'))
    test_case_id: Mapped[int] = mapped_column(ForeignKey('test_cases.id', ondelete='CASCADE'))
    passed: Mapped[bool] = mapped_column(Boolean)
    actual_output: Mapped[str | None] = mapped_column(Text)
    error_message: Mapped[str | None] = mapped_column(Text)
    execution_ms: Mapped[int | None] = mapped_column(Integer)

class UserProgress(Base):
    __tablename__='user_progress'
    id: Mapped[int] = mapped_column(ID_TYPE, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id', ondelete='CASCADE'))
    topic_id: Mapped[int] = mapped_column(ForeignKey('topics.id', ondelete='CASCADE'))
    attempted: Mapped[int] = mapped_column(Integer, default=0)
    solved: Mapped[int] = mapped_column(Integer, default=0)
    accuracy: Mapped[float] = mapped_column(Float, default=0)
    hints_used: Mapped[int] = mapped_column(Integer, default=0)
    time_spent_seconds: Mapped[int] = mapped_column(Integer, default=0)
    __table_args__ = (UniqueConstraint('user_id', 'topic_id'),)

class UserProblemProgress(Base):
    __tablename__='user_problem_progress'
    id: Mapped[int] = mapped_column(ID_TYPE, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id', ondelete='CASCADE'))
    problem_id: Mapped[int] = mapped_column(ForeignKey('problems.id', ondelete='CASCADE'))
    attempts: Mapped[int] = mapped_column(Integer, default=0)
    solved: Mapped[bool] = mapped_column(Boolean, default=False)
    hints_used: Mapped[int] = mapped_column(Integer, default=0)
    time_spent_seconds: Mapped[int] = mapped_column(Integer, default=0)
    __table_args__ = (UniqueConstraint('user_id', 'problem_id'),)

class InterviewQuestion(Base):
    __tablename__='interview_questions'
    id: Mapped[int] = mapped_column(ID_TYPE, primary_key=True)
    round: Mapped[str] = mapped_column(Enum('technical','project','hr','managerial'))
    category: Mapped[str | None] = mapped_column(String(80))
    question: Mapped[str] = mapped_column(Text)
    ideal_answer: Mapped[str | None] = mapped_column(Text)
    difficulty: Mapped[str] = mapped_column(Enum('easy','medium','hard'), default='medium')
