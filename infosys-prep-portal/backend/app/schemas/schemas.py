from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Literal, Optional

class RegisterRequest(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    email: EmailStr
    password: str = Field(min_length=8, max_length=72)

    @field_validator('password')
    @classmethod
    def password_fits_bcrypt(cls, value: str) -> str:
        if len(value.encode('utf-8')) > 72:
            raise ValueError('Password must be at most 72 UTF-8 bytes')
        return value

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class ForgotPasswordRequest(BaseModel):
    email: EmailStr

class ResetPasswordRequest(BaseModel):
    token: str = Field(min_length=1, max_length=2048)
    new_password: str = Field(min_length=8, max_length=72)

    @field_validator('new_password')
    @classmethod
    def reset_password_fits_bcrypt(cls, value: str) -> str:
        if len(value.encode('utf-8')) > 72:
            raise ValueError('Password must be at most 72 UTF-8 bytes')
        return value

class ProfileUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=120)
    headline: str | None = Field(default=None, max_length=180)
    avatar_url: str | None = Field(default=None, max_length=500)
    phone: str | None = Field(default=None, max_length=40)
    location: str | None = Field(default=None, max_length=160)
    education: list[dict[str, str]] | None = Field(default=None, max_length=10)
    career: str | None = Field(default=None, max_length=5000)
    technical_skills: list[str] | None = Field(default=None, max_length=100)
    learning_goals: list[str] | None = Field(default=None, max_length=30)
    preparation_tracks: list[str] | None = Field(default=None, max_length=30)
    preferences: dict[str, str | bool | int] | None = None

    @field_validator('technical_skills', 'learning_goals', 'preparation_tracks')
    @classmethod
    def validate_profile_lists(cls, values: list[str] | None) -> list[str] | None:
        if values is not None and any(not item.strip() or len(item) > 120 for item in values):
            raise ValueError('List entries must contain 1 to 120 characters')
        return [item.strip() for item in values] if values is not None else None

class PasswordChangeRequest(BaseModel):
    current_password: str = Field(min_length=1, max_length=72)
    new_password: str = Field(min_length=8, max_length=72)

    @field_validator('new_password')
    @classmethod
    def password_fits_bcrypt(cls, value: str) -> str:
        if len(value.encode('utf-8')) > 72:
            raise ValueError('Password must be at most 72 UTF-8 bytes')
        return value

class DeleteAccountRequest(BaseModel):
    password: str = Field(min_length=1, max_length=72)
    confirmation: str = Field(pattern='^DELETE$')

class ResumeEducation(BaseModel):
    degree: str = Field(default='', max_length=160)
    specialization: str = Field(default='', max_length=160)
    institution: str = Field(default='', max_length=180)
    graduation_year: str = Field(default='', max_length=20)
    grade: str = Field(default='', max_length=40)

class ResumeProject(BaseModel):
    title: str = Field(default='', max_length=180)
    description: str = Field(default='', max_length=2500)
    technologies: list[str] = Field(default_factory=list, max_length=40)
    responsibilities: list[str] = Field(default_factory=list, max_length=30)
    outcomes: list[str] = Field(default_factory=list, max_length=30)
    github_url: str = Field(default='', max_length=500)
    demo_url: str = Field(default='', max_length=500)

class ResumeExperience(BaseModel):
    organization: str = Field(default='', max_length=180)
    role: str = Field(default='', max_length=160)
    start_date: str = Field(default='', max_length=30)
    end_date: str = Field(default='', max_length=30)
    current: bool = False
    responsibilities: list[str] = Field(default_factory=list, max_length=30)
    accomplishments: list[str] = Field(default_factory=list, max_length=30)

class ResumeCertification(BaseModel):
    name: str = Field(default='', max_length=180)
    issuer: str = Field(default='', max_length=180)
    issue_date: str = Field(default='', max_length=30)
    credential_url: str = Field(default='', max_length=500)
    achievements: list[str] = Field(default_factory=list, max_length=30)

class ResumeContent(BaseModel):
    full_name: str = Field(default='', max_length=120)
    email: EmailStr | None = None
    phone: str = Field(default='', max_length=40)
    location: str = Field(default='', max_length=160)
    linkedin_url: str = Field(default='', max_length=500)
    github_url: str = Field(default='', max_length=500)
    portfolio_url: str = Field(default='', max_length=500)
    summary: str = Field(default='', max_length=3000)
    skills: dict[str, list[str]] = Field(default_factory=lambda: {
        'programming_languages': [], 'frameworks_libraries': [], 'databases': [],
        'developer_tools': [], 'other': [],
    })
    education: list[ResumeEducation] = Field(default_factory=list, max_length=20)
    projects: list[ResumeProject] = Field(default_factory=list, max_length=30)
    experience: list[ResumeExperience] = Field(default_factory=list, max_length=30)
    certifications: list[ResumeCertification] = Field(default_factory=list, max_length=40)
    achievements: list[str] = Field(default_factory=list, max_length=50)
    included_sections: list[str] = Field(default_factory=lambda: ['summary','skills','education','projects','experience','certifications','achievements'], max_length=12)

    @field_validator('email', mode='before')
    @classmethod
    def blank_email_is_optional(cls, value):
        return None if value == '' else value

class ResumeSaveRequest(BaseModel):
    resume_title: str = Field(default='My Resume', min_length=1, max_length=160)
    template_name: Literal['ats','modern','developer'] = 'ats'
    section_order: list[str] = Field(default_factory=lambda: ['summary','skills','projects','experience','education','certifications','achievements'], max_length=12)
    resume_content: ResumeContent

    @field_validator('section_order')
    @classmethod
    def validate_section_order(cls, value: list[str]) -> list[str]:
        allowed={'summary','skills','projects','experience','education','certifications','achievements'}
        if len(value) != len(set(value)) or any(section not in allowed for section in value):
            raise ValueError('Section order contains invalid or duplicate entries')
        return value

class Token(BaseModel):
    access_token: str
    token_type: str = 'bearer'

class ProblemSummary(BaseModel):
    id: int
    title: str
    slug: str
    difficulty: str
    topic: str
    round: str | None = None
    level: str | None = None
    pattern: str | None = None
    is_solved: bool = False
    attempts: int = 0

class VisibleTestCase(BaseModel):
    input: str
    expected_output: str

class ProblemDetail(ProblemSummary):
    statement: str
    input_format: Optional[str]
    output_format: Optional[str]
    constraints_text: Optional[str]
    starter_code: Optional[str]
    sample_input: Optional[str] = None
    sample_output: Optional[str] = None
    core_concept: Optional[str] = None
    common_mistake: Optional[str] = None
    edge_cases: Optional[str] = None
    expected_approach: Optional[str] = None
    brute_force_approach: Optional[str] = None
    optimized_approach: Optional[str] = None
    constraints_rationale: Optional[str] = None
    time_complexity: Optional[str] = None
    space_complexity: Optional[str] = None
    time_limit_ms: int
    memory_limit_mb: int
    hint_count: int
    visible_test_cases: list[VisibleTestCase] = []

class ProblemHint(BaseModel):
    level: int
    text: str

class ProblemSolution(BaseModel):
    explanation: str | None
    core_concept: str | None
    expected_approach: str | None
    brute_force_approach: str | None
    optimized_approach: str | None
    time_complexity: str | None
    space_complexity: str | None
    solution: str

class InterviewQuestionSummary(BaseModel):
    id: int
    round: str
    category: str | None
    question: str
    ideal_answer: str | None
    difficulty: str

class SubmitRequest(BaseModel):
    problem_id: int = Field(gt=0)
    language: Literal['python', 'java', 'cpp', 'javascript']
    source_code: str = Field(min_length=1, max_length=100_000)
    hints_used: int = Field(default=0, ge=0, le=3)
    time_taken_seconds: int = Field(default=0, ge=0, le=86_400)

class SubmissionResponse(BaseModel):
    submission_id: int
    status: str
    total_hidden: int
    passed_hidden: int
    failure_category: str | None
    message: str
    execution_ms: int | None = None
    memory_kb: int | None = None

class RunRequest(BaseModel):
    problem_id: int = Field(gt=0)
    language: Literal['python', 'java', 'cpp', 'javascript', 'c']
    source_code: str = Field(min_length=1, max_length=100_000)

class RunResponse(BaseModel):
    status: str
    total_visible: int
    passed_visible: int
    message: str
    execution_ms: int | None = None
    memory_kb: int | None = None

class TopicProgress(BaseModel):
    topic: str
    attempted: int
    solved: int
    accuracy: float
    hints_used: int
    time_spent_seconds: int
    recommendation: str
