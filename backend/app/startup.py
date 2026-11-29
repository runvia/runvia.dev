from sqlmodel import Session, select

from app.auth import hash_password
from app.config import get_settings
from app.db import engine
from app.models.user import User


def ensure_default_admin(
    username: str | None = None,
    password: str | None = None,
) -> None:
    if username is None:
        username = get_settings().admin_username
    if password is None:
        if get_settings().admin_password is None:
            password = get_settings().admin_password
        else:
            password = get_settings().admin_password.get_secret_value()

    if not username or not password:
        print("[startup] Skipping admin seed: ADMIN_USERNAME/PASSWORD not set")
        return

    with Session(engine) as session:
        existing = session.exec(select(User).where(User.username == username)).first()
        if existing:
            return
        user = User(
            username=username,
            hashed_password=hash_password(password),
            is_active=True,
            is_superuser=True,
        )
        session.add(user)
        session.commit()
        print(f"[startup] Created default admin user: {username}")
