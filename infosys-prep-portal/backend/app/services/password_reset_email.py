import logging
import smtplib
import ssl
from email.message import EmailMessage

from ..core.config import settings

logger = logging.getLogger(__name__)


def password_reset_email_is_configured() -> bool:
    has_credentials = not settings.smtp_username or bool(
        settings.smtp_password and settings.smtp_password.get_secret_value()
    )
    return bool(settings.smtp_host and settings.smtp_from_email and has_credentials)


def send_password_reset_email(recipient: str, reset_url: str) -> None:
    message = EmailMessage()
    message['Subject'] = 'Reset your Infosys Prep Lab password'
    message['From'] = settings.smtp_from_email
    message['To'] = recipient
    message.set_content(
        'We received a request to reset your Infosys Prep Lab password.\n\n'
        f'Use this link within {settings.password_reset_token_minutes} minutes:\n'
        f'{reset_url}\n\n'
        'If you did not request this, you can ignore this email.'
    )

    tls_context = ssl.create_default_context()
    if settings.smtp_use_ssl:
        connection = smtplib.SMTP_SSL(
            settings.smtp_host,
            settings.smtp_port,
            timeout=10,
            context=tls_context,
        )
    else:
        connection = smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=10)

    try:
        with connection as server:
            if not settings.smtp_use_ssl and settings.smtp_starttls:
                server.starttls(context=tls_context)
            if settings.smtp_username:
                password = settings.smtp_password.get_secret_value() if settings.smtp_password else ''
                server.login(settings.smtp_username, password)
            server.send_message(message)
    except Exception:
        logger.exception('Could not send a password reset email')