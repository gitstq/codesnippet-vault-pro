"""Tag data models."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class TagBase(BaseModel):
    """Base tag model."""

    name: str = Field(..., min_length=1, max_length=50)
    color: Optional[str] = Field(default=None, max_length=7)
    description: Optional[str] = Field(default=None, max_length=200)


class TagCreate(TagBase):
    """Tag creation model."""

    pass


class Tag(TagBase):
    """Tag database model."""

    id: int
    user_id: int
    usage_count: int = Field(default=0)
    created_at: datetime

    model_config = {"from_attributes": True}


class TagResponse(Tag):
    """Tag API response model."""

    pass


class TagStats(BaseModel):
    """Tag statistics model."""

    total_tags: int
    most_used: list[TagResponse]
    recently_created: list[TagResponse]
