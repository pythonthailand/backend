from pydantic import BaseModel, field_validator
from datetime import datetime
from typing import Optional


class MemberRegister(BaseModel):
    email: str
    username: str
    password: str
    full_name: Optional[str] = ""
    phone: Optional[str] = ""


class MemberLogin(BaseModel):
    username: str
    password: str


class MemberResponse(BaseModel):
    id: int
    email: str
    username: str
    full_name: str
    phone: str
    is_active: bool
    theme_preference: str = "light"
    created_at: datetime

    model_config = {"from_attributes": True}


class ThemeUpdate(BaseModel):
    theme: str

    @field_validator("theme")
    @classmethod
    def validate_theme(cls, v):
        if v not in {"light", "dark"}:
            raise ValueError("must be 'light' or 'dark'")
        return v


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    member: MemberResponse
