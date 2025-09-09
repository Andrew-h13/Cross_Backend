from fastapi import APIRouter, Depends
from app.auth import oauth2_scheme, decoded_access_token

router = APIRouter()

@router.get("/me")
def get_me(token: str = Depends(oauth2_scheme)):
    user_email = decoded_access_token(token)
    return {"email": user_email}
