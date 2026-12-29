import uuid
from pathlib import Path
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Response, UploadFile, File
from sqlalchemy.orm import Session
from sqlalchemy import delete, func, select
from sqlalchemy.exc import IntegrityError, OperationalError
from urllib.parse import urlencode
from ..core.config import AVATAR_UPLOAD_DIR, settings
from ..db import get_db
from ..models import Submission, User, UserProblemProgress, UserProfile, UserProgress, UserResume
from ..schemas.schemas import DeleteAccountRequest, ForgotPasswordRequest, LoginRequest, PasswordChangeRequest, ProfileUpdate, RegisterRequest, ResetPasswordRequest, Token
from ..core.security import create_password_reset_token, create_token, get_password_reset_user_id, hash_password, verify_password, verify_password_reset_token
from ..services.password_reset_email import password_reset_email_is_configured, send_password_reset_email
from .deps import current_user

ALLOWED_IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.webp'}
ALLOWED_CONTENT_TYPES = {'image/jpeg', 'image/png', 'image/gif', 'image/webp'}
MAX_AVATAR_SIZE = 5 * 1024 * 1024  # 5 MB

router=APIRouter(prefix='/auth', tags=['auth'])

def _find_user_by_email(db: Session, email: str):
    return db.scalar(select(User).where(func.lower(User.email) == email.lower()))


@router.get('/me')
def get_current_user(db:Session=Depends(get_db), user:User=Depends(current_user)):
    profile=db.get(UserProfile,user.id)
    if profile is None:
        profile=UserProfile(user_id=user.id,education=[],technical_skills=[],learning_goals=[],preparation_tracks=[],preferences={})
        db.add(profile)
        db.commit()
    attempted=db.scalar(
        select(func.coalesce(func.sum(UserProblemProgress.attempts),0))
        .where(UserProblemProgress.user_id==user.id)
    ) or 0
    solved=db.scalar(
        select(func.count(UserProblemProgress.id))
        .where(UserProblemProgress.user_id==user.id,UserProblemProgress.solved.is_(True))
    ) or 0
    return {
        'id':user.id,
        'name':user.name,
        'email':user.email,
        'headline':profile.headline,
        'avatar_url':profile.avatar_url,
        'phone':profile.phone,
        'location':profile.location,
        'education':profile.education or [],
        'career':profile.career,
        'technical_skills':profile.technical_skills or [],
        'learning_goals':profile.learning_goals or [],
        'preparation_tracks':profile.preparation_tracks or [],
        'preferences':profile.preferences or {},
        'attempted':int(attempted),
        'solved':int(solved),
    }

@router.put('/me')
def update_current_user(req:ProfileUpdate, db:Session=Depends(get_db), user:User=Depends(current_user)):
    changes=req.model_dump(exclude_unset=True)
    if 'name' in changes:
        user.name=changes.pop('name').strip()
    profile=db.get(UserProfile,user.id)
    if profile is None:
        profile=UserProfile(user_id=user.id,education=[],technical_skills=[],learning_goals=[],preparation_tracks=[],preferences={})
        db.add(profile)
    for key,value in changes.items():
        setattr(profile,key,value)
    db.commit()
    return get_current_user(db,user)

@router.post('/upload-avatar')
async def upload_avatar(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user: User = Depends(current_user)
):
    ext = Path(file.filename or '').suffix.lower()
    if ext not in ALLOWED_IMAGE_EXTENSIONS:
        raise HTTPException(400, f'Unsupported file type. Allowed formats: {", ".join(sorted(ALLOWED_IMAGE_EXTENSIONS))}')

    if file.content_type and file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(400, f'Invalid image content type: {file.content_type}')

    content = await file.read()
    if not content:
        raise HTTPException(400, 'Uploaded file is empty')
    if len(content) > MAX_AVATAR_SIZE:
        raise HTTPException(400, 'File size exceeds maximum limit of 5MB')

    AVATAR_UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    filename = f"avatar_{user.id}_{uuid.uuid4().hex[:10]}{ext}"
    target_path = AVATAR_UPLOAD_DIR / filename
    target_path.write_bytes(content)

    avatar_url = f"/api/uploads/avatars/{filename}"

    profile = db.get(UserProfile, user.id)
    if profile is None:
        profile = UserProfile(
            user_id=user.id,
            education=[],
            technical_skills=[],
            learning_goals=[],
            preparation_tracks=[],
            preferences={}
        )
        db.add(profile)

    profile.avatar_url = avatar_url
    db.commit()

    return {'avatar_url': avatar_url, 'message': 'Profile photo uploaded successfully'}

@router.delete('/avatar', status_code=204)
def delete_avatar(db: Session = Depends(get_db), user: User = Depends(current_user)):
    profile = db.get(UserProfile, user.id)
    if profile and profile.avatar_url:
        profile.avatar_url = None
        db.commit()
    return Response(status_code=204)

@router.post('/change-password', status_code=204)
def change_password(req:PasswordChangeRequest, db:Session=Depends(get_db), user:User=Depends(current_user)):
    if not verify_password(req.current_password,user.password_hash):
        raise HTTPException(400,'Current password is incorrect')
    user.password_hash=hash_password(req.new_password)
    db.commit()
    return Response(status_code=204)

@router.delete('/me', status_code=204)
def delete_current_user(req:DeleteAccountRequest, db:Session=Depends(get_db), user:User=Depends(current_user)):
    if not verify_password(req.password,user.password_hash):
        raise HTTPException(400,'Password is incorrect')
    if req.confirmation!='DELETE':
        raise HTTPException(422,'Type DELETE to confirm account removal')
    db.execute(delete(UserProblemProgress).where(UserProblemProgress.user_id==user.id))
    db.execute(delete(UserProgress).where(UserProgress.user_id==user.id))
    db.execute(delete(Submission).where(Submission.user_id==user.id))
    db.execute(delete(UserProfile).where(UserProfile.user_id==user.id))
    db.execute(delete(UserResume).where(UserResume.user_id==user.id))
    db.delete(user)
    db.commit()
    return Response(status_code=204)

@router.post('/register', response_model=Token)
def register(req:RegisterRequest, db:Session=Depends(get_db)):
    try:
        if _find_user_by_email(db, req.email):
            raise HTTPException(409,'Email already registered')
    except OperationalError as error:
        db.rollback()
        raise HTTPException(503,'Account storage is unavailable. Please try again later.') from error
    user=User(name=req.name.strip(),email=req.email.lower(),password_hash=hash_password(req.password))
    db.add(user)
    try:
        db.commit()
    except IntegrityError as error:
        db.rollback()
        raise HTTPException(409,'Email already registered') from error
    except OperationalError as error:
        db.rollback()
        raise HTTPException(503,'Account storage is unavailable. Please try again later.') from error
    db.refresh(user)
    return Token(access_token=create_token(user.id))
@router.post('/login', response_model=Token)
def login(req:LoginRequest, db:Session=Depends(get_db)):
    try:
        user=_find_user_by_email(db, req.email)
    except OperationalError as error:
        db.rollback()
        raise HTTPException(503,'Account storage is unavailable. Please try again later.') from error
    if not user or not verify_password(req.password,user.password_hash): raise HTTPException(401,'Invalid credentials')
    return Token(access_token=create_token(user.id))


@router.post('/forgot-password')
def forgot_password(
    req: ForgotPasswordRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
):
    if not password_reset_email_is_configured():
        raise HTTPException(503, 'Password reset email is not configured. Contact the administrator.')

    user = _find_user_by_email(db, req.email)
    if user:
        token = create_password_reset_token(user.id, user.password_hash)
        reset_url = (
            f"{settings.frontend_base_url.rstrip('/')}/forgot-password?"
            f"{urlencode({'token': token})}"
        )
        background_tasks.add_task(send_password_reset_email, user.email, reset_url)

    return {'message': 'If an account exists for this email, password reset instructions have been sent.'}


@router.post('/reset-password')
def reset_password(req: ResetPasswordRequest, db: Session = Depends(get_db)):
    user_id = get_password_reset_user_id(req.token)
    user = db.get(User, user_id) if user_id is not None else None
    if not user or not verify_password_reset_token(req.token, user.id, user.password_hash):
        raise HTTPException(400, 'This password reset link is invalid or expired.')

    user.password_hash = hash_password(req.new_password)
    db.commit()
    return {'message': 'Password updated. You can now log in.'}
