from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from sqlalchemy.orm import Session
from ..db import get_db
from ..models import User
from ..core.config import settings

bearer = HTTPBearer()
optional_bearer = HTTPBearer(auto_error=False)

def current_user(creds: HTTPAuthorizationCredentials = Depends(bearer), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(creds.credentials, settings.jwt_secret, algorithms=[settings.jwt_algorithm])
        if payload.get('type', 'access') != 'access':
            raise JWTError('Invalid token type')
        uid=int(payload['sub'])
    except (JWTError, KeyError, ValueError): raise HTTPException(401,'Invalid or expired token')
    user=db.get(User,uid)
    if not user: raise HTTPException(401,'User not found')
    return user

def optional_user(
    creds: HTTPAuthorizationCredentials | None = Depends(optional_bearer),
    db: Session = Depends(get_db),
):
    """Resolve valid authentication when present; public reads allow anonymous browsing."""
    if creds is None:
        return None
    try:
        payload = jwt.decode(
            creds.credentials,
            settings.jwt_secret,
            algorithms=[settings.jwt_algorithm],
        )
        if payload.get('type', 'access') != 'access':
            return None
        uid = int(payload['sub'])
    except (JWTError, KeyError, ValueError):
        return None
    return db.get(User, uid)
