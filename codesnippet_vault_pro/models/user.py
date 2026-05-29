"""User data models."""

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, EmailStr, Field, field_validator


class UserRole(str, Enum):
    """User roles."""

    ADMIN = "admin"
    USER = "user"
    GUEST = "guest"


class UserBase(BaseModel):
    """Base user model."""

    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    full_name: Optional[str] = Field(default=None, max_length=100)
    bio: Optional[str] = Field(default=None, max_length=500)
    avatar_url: Optional[str] = Field(default=None)
    is_active: bool = Field(default=True)


class UserCreate(UserBase):
    """User creation model."""

    password: str = Field(..., min_length=8, max_length=128)

    @field_validator("password")
    @classmethod
    def validate_password(cls, v: str) -> str:
        """Validate password strength."""
        if not any(c.isupper() for c in v):
            raise ValueError("Password must contain at least one uppercase letter")
        if not any(c.islower() for c in v):
            raise ValueError("Password must contain at least one lowercase letter")
        if not any(c.isdigit() for c in v):
            raise ValueError("Password must contain at least one digit")
        return v


class UserUpdate(BaseModel):
    """User update model."""

    full_name: Optional[str] = Field(default=None, max_length=100)
    bio: Optional[str] = Field(default=None, max_length=500)
    avatar_url: Optional[str] = Field(default=None)
    is_active: Optional[bool] = Field(default=None)


class UserPasswordUpdate(BaseModel):
    """User password update model."""

    current_password: str = Field(...)
    new_password: str = Field(..., min_length=8, max_length=128)


class User(UserBase):
    """User database model."""

    id: int
    role: UserRole = Field(default=UserRole.USER)
    created_at: datetime
    updated_at: datetime
    last_login: Optional[datetime] = Field(default=None)

    model_config = {"from_attributes": True}


class UserResponse(User):
    """User API response model."""

    snippet_count: int = Field(default=0)
    team_count: int = Field(default=0)


class UserLogin(BaseModel):
    """User login model."""

    username: str = Field(...)
    password: str = Field(...)


class Token(BaseModel):
    """Token model."""

    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int


class TokenPayload(BaseModel):
    """Token payload model."""

    sub: int
    exp: datetime
    type: str
