from datetime import datetime, timedelta, timezone
import hashlib
import hmac
import bcrypt
from jose import JWTError, jwt
from .config import settings

def hash_password(value: str) -> str:
    password = value.encode('utf-8')
    if len(password) > 72:
        raise ValueError('Password must be at most 72 UTF-8 bytes')
    return bcrypt.hashpw(password, bcrypt.gensalt()).decode('ascii')


def verify_password(value: str, hashed: str) -> bool:
    password = value.encode('utf-8')
    if len(password) > 72:
        return False
    try:
        return bcrypt.checkpw(password, hashed.encode('ascii'))
    except (ValueError, TypeError):
        return False


def create_token(user_id: int) -> str:
    exp = datetime.now(timezone.utc) + timedelta(minutes=settings.access_token_minutes)
    return jwt.encode({'sub': str(user_id), 'type': 'access', 'exp': exp}, settings.jwt_secret, algorithm=settings.jwt_algorithm)


def create_password_reset_token(user_id: int, password_hash: str) -> str:
    exp = datetime.now(timezone.utc) + timedelta(minutes=settings.password_reset_token_minutes)
    password_fingerprint = hashlib.sha256(password_hash.encode('ascii')).hexdigest()
    payload = {
        'sub': str(user_id),
        'type': 'password_reset',
        'password_fingerprint': password_fingerprint,
        'exp': exp,
    }
    return jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)


def get_password_reset_user_id(token: str) -> int | None:
    try:
        payload = jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm])
        if payload.get('type') != 'password_reset':
            return None
        return int(payload['sub'])
    except (JWTError, KeyError, TypeError, ValueError):
        return None


def verify_password_reset_token(token: str, user_id: int, password_hash: str) -> bool:
    try:
        payload = jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm])
        expected_fingerprint = hashlib.sha256(password_hash.encode('ascii')).hexdigest()
        return (
            payload.get('type') == 'password_reset'
            and payload.get('sub') == str(user_id)
            and hmac.compare_digest(payload.get('password_fingerprint', ''), expected_fingerprint)
        )
    except (JWTError, TypeError, ValueError):
        return False
