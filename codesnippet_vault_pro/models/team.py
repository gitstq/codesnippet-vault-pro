"""Team data models."""

from datetime import datetime
from enum import Enum
from typing import List, Optional

from pydantic import BaseModel, Field


class TeamRole(str, Enum):
    """Team member roles."""

    OWNER = "owner"
    ADMIN = "admin"
    MEMBER = "member"
    VIEWER = "viewer"


class TeamBase(BaseModel):
    """Base team model."""

    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(default=None, max_length=500)
    avatar_url: Optional[str] = Field(default=None)
    is_public: bool = Field(default=False)


class TeamCreate(TeamBase):
    """Team creation model."""

    pass


class TeamUpdate(BaseModel):
    """Team update model."""

    name: Optional[str] = Field(default=None, min_length=1, max_length=100)
    description: Optional[str] = Field(default=None, max_length=500)
    avatar_url: Optional[str] = Field(default=None)
    is_public: Optional[bool] = Field(default=None)


class Team(TeamBase):
    """Team database model."""

    id: int
    owner_id: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class TeamResponse(Team):
    """Team API response model."""

    member_count: int = Field(default=0)
    snippet_count: int = Field(default=0)


class TeamMember(BaseModel):
    """Team member model."""

    id: int
    team_id: int
    user_id: int
    username: str
    role: TeamRole
    joined_at: datetime

    model_config = {"from_attributes": True}


class TeamMemberAdd(BaseModel):
    """Add team member model."""

    user_id: int
    role: TeamRole = Field(default=TeamRole.MEMBER)


class TeamMemberUpdate(BaseModel):
    """Update team member model."""

    role: TeamRole


class TeamInvite(BaseModel):
    """Team invite model."""

    id: int
    team_id: int
    email: str
    role: TeamRole
    invited_by: int
    created_at: datetime
    expires_at: datetime
    is_accepted: bool = Field(default=False)

    model_config = {"from_attributes": True}


class TeamStats(BaseModel):
    """Team statistics model."""

    total_teams: int
    total_members: int
    total_snippets: int
    recent_activity: List[dict]
