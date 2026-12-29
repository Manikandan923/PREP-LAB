import pytest
from fastapi import HTTPException
from fastapi.security import HTTPAuthorizationCredentials
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.api.auth import login, register, reset_password
from app.api.deps import current_user
from app.core.security import create_password_reset_token, verify_password
from app.models.models import User
from app.schemas.schemas import LoginRequest, RegisterRequest, ResetPasswordRequest


def test_login_and_registration_treat_email_case_insensitively():
    engine = create_engine(
        'sqlite://',
        connect_args={'check_same_thread': False},
        poolclass=StaticPool,
    )
    User.__table__.create(engine)

    try:
        with Session(engine) as db:
            register(RegisterRequest(
                name='Test User',
                email='Case.Sensitive@Example.com',
                password='correct-horse-battery',
            ), db)

            token = login(LoginRequest(
                email='case.sensitive@example.com',
                password='correct-horse-battery',
            ), db)

            assert token.access_token
            with pytest.raises(HTTPException) as error:
                register(RegisterRequest(
                    name='Duplicate User',
                    email='CASE.SENSITIVE@example.com',
                    password='another-valid-password',
                ), db)
            assert error.value.status_code == 409
    finally:
        engine.dispose()


def test_password_reset_token_is_single_use_and_not_an_access_token():
    engine = create_engine(
        'sqlite://',
        connect_args={'check_same_thread': False},
        poolclass=StaticPool,
    )
    User.__table__.create(engine)

    try:
        with Session(engine) as db:
            register(RegisterRequest(
                name='Test User',
                email='reset.user@example.com',
                password='original-password',
            ), db)
            user = db.scalar(select(User).where(User.email == 'reset.user@example.com'))
            reset_token = create_password_reset_token(user.id, user.password_hash)

            response = reset_password(ResetPasswordRequest(
                token=reset_token,
                new_password='updated-password',
            ), db)

            assert response['message'] == 'Password updated. You can now log in.'
            assert verify_password('updated-password', user.password_hash)
            with pytest.raises(HTTPException) as reset_error:
                reset_password(ResetPasswordRequest(
                    token=reset_token,
                    new_password='another-updated-password',
                ), db)
            assert reset_error.value.status_code == 400

            credentials = HTTPAuthorizationCredentials(scheme='Bearer', credentials=reset_token)
            with pytest.raises(HTTPException) as access_error:
                current_user(credentials, db)
            assert access_error.value.status_code == 401
    finally:
        engine.dispose()