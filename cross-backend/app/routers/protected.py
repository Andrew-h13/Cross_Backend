from fastapi import APIRouter, Depends, HTTPException
from app.auth import oauth2_scheme, decoded_access_token

router = APIRouter()

def get_current_user(token: str = Depends(oauth2_scheme)) -> str:
    """
    Reusable dependency that decodes the JWT and returns the user email.
    Raises 401 if token is invalid.
    """
    try:
        user_email = decoded_access_token(token)
        return user_email
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")

@router.get("/")
def protected_route(current_user: str = Depends(get_current_user)):
    return {"message": f"Hello {current_user}, you're authenticated!"}
