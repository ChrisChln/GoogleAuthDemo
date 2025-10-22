from fastapi import APIRouter, Request, HTTPException
from urllib.parse import urlencode
import os, requests, jwt, time

router = APIRouter()

@router.get("/google")
def google_login():
    """Create Google OAuth Login URL"""
    params = {
        "client_id": os.getenv("GOOGLE_CLIENT_ID"),
        "redirect_uri": os.getenv("GOOGLE_REDIRECT_URI"),
        "response_type": "code",
        "scope": "openid email profile",
        "access_type": "offline",
        "prompt": "consent"
    }
    url = f"https://accounts.google.com/o/oauth2/v2/auth?{urlencode(params)}"
    return {"auth_url": url}


@router.get("/google/callback")
def google_callback(request: Request, code: str):
    """Handle Google OAuth Callback"""
    token_data = {
        "code": code,
        "client_id": os.getenv("GOOGLE_CLIENT_ID"),
        "client_secret": os.getenv("GOOGLE_CLIENT_SECRET"),
        "redirect_uri": os.getenv("GOOGLE_REDIRECT_URI"),
        "grant_type": "authorization_code"
    }

    r = requests.post("https://oauth2.googleapis.com/token", data=token_data)
    token_info = r.json()
    access_token = token_info.get("access_token")

    if not access_token:
        raise HTTPException(status_code=400, detail="Failed to obtain access token")

    user_info = requests.get(
        "https://www.googleapis.com/oauth2/v1/userinfo",
        headers={"Authorization": f"Bearer {access_token}"}
    ).json()

    if "email" not in user_info:
        raise HTTPException(status_code=400, detail="Invalid Google login")

    db = request.app.state.db
    user = db.create_or_update_user(user_info)

    payload = {
        "user_id": str(user["_id"]),
        "email": user_info["email"],
        "exp": time.time() + 3600
    }
    token = jwt.encode(payload, os.getenv("JWT_SECRET"), algorithm="HS256")

    return {"jwt": token, "user": user_info}


@router.get("/verify")
def verify_token(token: str):
    """Test JWT Token Validity"""
    try:
        decoded = jwt.decode(token, os.getenv("JWT_SECRET"), algorithms=["HS256"])
        return {"valid": True, "decoded": decoded}
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")