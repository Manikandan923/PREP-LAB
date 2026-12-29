from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..db import get_db
from ..models import User, UserProfile, UserResume
from ..schemas.schemas import ResumeSaveRequest
from ..services.resume_service import build_resume_data, create_resume_pdf, safe_filename, validate_resume_payload
from .deps import current_user

router = APIRouter(prefix='/profile/resume', tags=['resume'])


def _serialize(resume: UserResume) -> dict:
    return {
        'id': resume.id,
        'resume_title': resume.resume_title,
        'template_name': resume.template_name,
        'resume_content': resume.resume_content,
        'section_order': resume.section_order,
    }


@router.get('-data')
def get_resume_data(db: Session = Depends(get_db), user: User = Depends(current_user)):
    profile = db.get(UserProfile, user.id)
    return build_resume_data(user, profile)


@router.get('')
def get_resume(db: Session = Depends(get_db), user: User = Depends(current_user)):
    resume = db.scalar(select(UserResume).where(UserResume.user_id == user.id).order_by(UserResume.id.desc()))
    return _serialize(resume) if resume else None


@router.post('')
def create_resume(req: ResumeSaveRequest, db: Session = Depends(get_db), user: User = Depends(current_user)):
    content = req.resume_content.model_dump(mode='json')
    try:
        validate_resume_payload(content, req.template_name, req.section_order)
    except ValueError as error:
        raise HTTPException(422, str(error)) from error
    resume = db.scalar(select(UserResume).where(UserResume.user_id == user.id).order_by(UserResume.id.desc()))
    if resume is None:
        resume = UserResume(user_id=user.id, resume_title=req.resume_title.strip(), template_name=req.template_name, resume_content=content, section_order=req.section_order)
        db.add(resume)
    else:
        resume.resume_title = req.resume_title.strip()
        resume.template_name = req.template_name
        resume.resume_content = content
        resume.section_order = req.section_order
    db.commit()
    db.refresh(resume)
    return _serialize(resume)


@router.put('/{resume_id}')
def update_resume(resume_id: int, req: ResumeSaveRequest, db: Session = Depends(get_db), user: User = Depends(current_user)):
    resume = db.scalar(select(UserResume).where(UserResume.id == resume_id, UserResume.user_id == user.id))
    if resume is None:
        raise HTTPException(404, 'Resume not found')
    content = req.resume_content.model_dump(mode='json')
    try:
        validate_resume_payload(content, req.template_name, req.section_order)
    except ValueError as error:
        raise HTTPException(422, str(error)) from error
    resume.resume_title = req.resume_title.strip()
    resume.template_name = req.template_name
    resume.resume_content = content
    resume.section_order = req.section_order
    db.commit()
    db.refresh(resume)
    return _serialize(resume)


@router.post('/preview')
def preview_resume(req: ResumeSaveRequest, user: User = Depends(current_user)):
    content = req.resume_content.model_dump(mode='json')
    try:
        validate_resume_payload(content, req.template_name, req.section_order)
    except ValueError as error:
        raise HTTPException(422, str(error)) from error
    return {
        'resume_title': req.resume_title,
        'template_name': req.template_name,
        'section_order': req.section_order,
        'resume_content': content,
    }


@router.post('/download')
def download_resume(req: ResumeSaveRequest, user: User = Depends(current_user)):
    content = req.resume_content.model_dump(mode='json')
    try:
        pdf = create_resume_pdf(req.resume_title, req.template_name, req.section_order, content)
    except ValueError as error:
        raise HTTPException(422, str(error)) from error
    filename = safe_filename(content.get('full_name') or req.resume_title)
    return Response(
        content=pdf,
        media_type='application/pdf',
        headers={'Content-Disposition': f'attachment; filename="{filename}"'},
    )
