from pathlib import Path
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent.parent
UPLOAD_DIR = BASE_DIR / "uploads"
AVATAR_UPLOAD_DIR = UPLOAD_DIR / "avatars"

class Settings(BaseSettings):
    database_url: str
    jwt_secret: str
    jwt_algorithm: str = 'HS256'
    access_token_minutes: int = 120
    password_reset_token_minutes: int = 15
    frontend_base_url: str = 'http://localhost:5173'
    smtp_host: str | None = None
    smtp_port: int = 587
    smtp_username: str | None = None
    smtp_password: SecretStr | None = None
    smtp_from_email: str | None = None
    smtp_use_ssl: bool = False
    smtp_starttls: bool = True
    judge0_url: str | None = None
    judge0_api_key: str | None = None
    judge0_auth_header: str = 'X-Auth-Token'
    judge0_python_id: int | None = None
    judge0_java_id: int | None = None
    judge0_cpp_id: int | None = None
    judge0_javascript_id: int | None = None
    judge0_c_id: int | None = None
    judge0_http_timeout_seconds: float = 5
    judge0_poll_timeout_seconds: float = 10
    judge0_poll_interval_seconds: float = 0.2
    judge0_max_cpu_time_seconds: float = 5
    judge0_max_memory_kb: int = 524288
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

settings = Settings()
