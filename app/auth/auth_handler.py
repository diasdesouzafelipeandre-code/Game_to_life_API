import os
import time
from typing import Dict

import jwt
from dotenv import load_dotenv

load_dotenv()

JWT_SECRET = os.getenv("secret")
JWT_ALGORITHM = os.getenv("algorithm")

if not JWT_SECRET or not JWT_ALGORITHM:
    raise RuntimeError("JWT environment variables 'secret' and 'algorithm' are required")


def token_response(token: str):
    return {
        "access_token": token
    }

def sign_jwt(user_id: str) -> Dict[str, str]:
    payload = {
        "user_id": user_id,
        "expires": time.time() + 600
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

    return token_response(token)

def decode_jwt(token: str) -> dict:
    try:
        decoded_token = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return decoded_token if decoded_token.get("expires", 0) >= time.time() else {}
    except Exception:
        return {}