"""Snippet data models."""

from datetime import datetime
from enum import Enum
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field, field_validator


class Language(str, Enum):
    """Programming languages supported."""

    PYTHON = "python"
    JAVASCRIPT = "javascript"
    TYPESCRIPT = "typescript"
    JAVA = "java"
    GO = "go"
    RUST = "rust"
    CPP = "cpp"
    C = "c"
    CSHARP = "csharp"
    RUBY = "ruby"
    PHP = "php"
    SWIFT = "swift"
    KOTLIN = "kotlin"
    SHELL = "shell"
    SQL = "sql"
    HTML = "html"
    CSS = "css"
    JSON = "json"
    YAML = "yaml"
    MARKDOWN = "markdown"
    OTHER = "other"


class SnippetBase(BaseModel):
    """Base snippet model."""

    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    code: str = Field(..., min_length=1, max_length=65536)
    language: Language = Field(default=Language.OTHER)
    tags: List[str] = Field(default_factory=list)
    is_public: bool = Field(default=False)
    is_favorite: bool = Field(default=False)


class SnippetCreate(SnippetBase):
    """Snippet creation model."""

    team_id: Optional[int] = Field(default=None)
    metadata: Dict[str, Any] = Field(default_factory=dict)


class SnippetUpdate(BaseModel):
    """Snippet update model."""

    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    code: Optional[str] = Field(default=None, min_length=1, max_length=65536)
    language: Optional[Language] = Field(default=None)
    tags: Optional[List[str]] = Field(default=None)
    is_public: Optional[bool] = Field(default=None)
    is_favorite: Optional[bool] = Field(default=None)
    metadata: Optional[Dict[str, Any]] = Field(default=None)


class Snippet(SnippetBase):
    """Snippet database model."""

    id: int
    user_id: int
    team_id: Optional[int] = Field(default=None)
    embedding: Optional[List[float]] = Field(default=None)
    metadata: Dict[str, Any] = Field(default_factory=dict)
    view_count: int = Field(default=0)
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class SnippetResponse(Snippet):
    """Snippet API response model."""

    username: Optional[str] = Field(default=None)
    team_name: Optional[str] = Field(default=None)
    similarity_score: Optional[float] = Field(default=None)


class SnippetSearchResult(BaseModel):
    """Snippet search result model."""

    snippet: SnippetResponse
    score: float
    matched_tags: List[str] = Field(default_factory=list)


class SnippetSearchQuery(BaseModel):
    """Snippet search query model."""

    query: str = Field(..., min_length=1, max_length=500)
    languages: Optional[List[Language]] = Field(default=None)
    tags: Optional[List[str]] = Field(default=None)
    is_public: Optional[bool] = Field(default=None)
    is_favorite: Optional[bool] = Field(default=None)
    team_id: Optional[int] = Field(default=None)
    limit: int = Field(default=20, ge=1, le=100)
    offset: int = Field(default=0, ge=0)
    use_semantic_search: bool = Field(default=True)

    @field_validator("limit")
    @classmethod
    def validate_limit(cls, v: int) -> int:
        """Validate limit parameter."""
        return min(v, 100)


class SnippetStats(BaseModel):
    """Snippet statistics model."""

    total_snippets: int
    total_public: int
    total_favorites: int
    language_distribution: Dict[str, int]
    tag_distribution: Dict[str, int]
    recent_snippets: List[SnippetResponse]
