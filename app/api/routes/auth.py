
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, EmailStr, Field

from app.core.supabase import supabase
from app.core.security import get_current_user

router = APIRouter(prefix="/auth", tags=["Authentication"])


class AuthRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


@router.post("/register")
async def register(data: AuthRequest):
    try:
        response = supabase.auth.sign_up({
            "email": str(data.email),
            "password": data.password
        })

        return {
            "message": "Registration request successful. Check your email if confirmation is required.",
            "user_id": str(response.user.id) if response.user else None,
            "session_created": response.session is not None
        }

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Registration failed. Check your details or try again."
        )


@router.post("/login")
async def login(data: AuthRequest):
    try:
        response = supabase.auth.sign_in_with_password({
            "email": str(data.email),
            "password": data.password
        })

        if response.session is None:
            raise HTTPException(
                status_code=401,
                detail="Login did not create a session."
            )

        return {
            "access_token": response.session.access_token,
            "refresh_token": response.session.refresh_token,
            "token_type": "bearer",
            "user_id": str(response.user.id)
        }

    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password."
        )


@router.post("/logout")
async def logout(current_user: dict = Depends(get_current_user)):
    try:
        client = supabase
        client.postgrest.auth(current_user["access_token"])

        client.auth.set_session(
            current_user["access_token"],
            ""
        )

        client.auth.sign_out()

        return {"message": "Logged out successfully."}

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Logout failed."
        )


@router.get("/me")
async def get_me(current_user: dict = Depends(get_current_user)):
    return {
        "id": current_user["id"],
        "email": current_user["email"]
    }
