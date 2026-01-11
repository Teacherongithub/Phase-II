from fastapi import Request, HTTPException, Depends
from jose import jwt, JWTError
from app.config import settings

async def get_current_user(request: Request):
    # Extract token from httpOnly cookie (standard for Better Auth)
    token = request.cookies.get("access_token")
    
    # Fallback to Authorization Header if cookie is missing
    if not token:
        auth_header = request.headers.get("Authorization")
        if auth_header and auth_header.startswith("Bearer "):
            token = auth_header.split(" ")[1]

    if not token:
        raise HTTPException(status_code=401, detail="Not authenticated")

    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return user_id
    except JWTError:
        raise HTTPException(status_code=401, detail="Could not validate credentials")