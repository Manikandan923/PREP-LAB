import os
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BACKEND_ROOT = PROJECT_ROOT / "infosys-prep-portal" / "backend"

sys.path.insert(0, str(BACKEND_ROOT))

os.environ.setdefault("DATABASE_URL", "sqlite:////tmp/infosys_prep.db")
os.environ.setdefault("JWT_SECRET", "change-this-server-secret")

from app.main import app

__all__ = ["app"]
