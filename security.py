"""Parole (bcrypt) și token-uri JWT."""
import os
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

# În producție cheia vine dintr-o variabilă de mediu, nu din cod.
SECRET_KEY = os.getenv("SECRET_KEY", "cheie-doar-pentru-dezvoltare-schimb-o")
ALGORITHM = "HS256"
TOKEN_EXPIRE_MINUTES = 60


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def verify_password(password: str, password_hash: str) -> bool:
    return bcrypt.checkpw(password.encode(), password_hash.encode())


def create_access_token(user_id: int, role: str) -> str:
    payload = {
        "sub": str(user_id),  # "subject" = cine este utilizatorul
        "role": role,
        "exp": datetime.now(timezone.utc) + timedelta(minutes=TOKEN_EXPIRE_MINUTES),
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def decode_token(token: str) -> dict:
    """Aruncă jwt.PyJWTError dacă tokenul e invalid sau expirat."""
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
