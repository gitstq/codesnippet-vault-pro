"""Database models for CodeSnippet Vault Pro."""

import json
from datetime import datetime
from typing import Any, Dict, List, Optional

from sqlalchemy import (
    JSON,
    Boolean,
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Table,
    Text,
    Float,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from codesnippet_vault_pro.db.base import Base


# Association table for snippet tags
snippet_tags = Table(
    "snippet_tags",
    Base.metadata,
    Column("snippet_id", Integer, ForeignKey("snippets.id"), primary_key=True),
    Column("tag_id", Integer, ForeignKey("tags.id"), primary_key=True),
)


class UserDB(Base):
    """User database model."""

    __tablename__ = "users"

    username: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    full_name: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    bio: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    avatar_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    is_superuser: Mapped[bool] = mapped_column(Boolean, default=False)
    role: Mapped[str] = mapped_column(String(20), default="user")
    last_login: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)

    # Relationships
    snippets: Mapped[List["SnippetDB"]] = relationship(
        "SnippetDB",
        back_populates="user",
        cascade="all, delete-orphan",
    )
    tags: Mapped[List["TagDB"]] = relationship(
        "TagDB",
        back_populates="user",
        cascade="all, delete-orphan",
    )
    owned_teams: Mapped[List["TeamDB"]] = relationship(
        "TeamDB",
        back_populates="owner",
        cascade="all, delete-orphan",
    )
    team_memberships: Mapped[List["TeamMemberDB"]] = relationship(
        "TeamMemberDB",
        back_populates="user",
        cascade="all, delete-orphan",
    )


class SnippetDB(Base):
    """Snippet database model."""

    __tablename__ = "snippets"

    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    code: Mapped[str] = mapped_column(Text)
    language: Mapped[str] = mapped_column(String(50), index=True)
    is_public: Mapped[bool] = mapped_column(Boolean, default=False)
    is_favorite: Mapped[bool] = mapped_column(Boolean, default=False)
    view_count: Mapped[int] = mapped_column(Integer, default=0)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    team_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("teams.id"),
        nullable=True,
    )
    metadata_json: Mapped[Optional[Dict[str, Any]]] = mapped_column(
        JSON,
        nullable=True,
        default=dict,
    )
    embedding: Mapped[Optional[List[float]]] = mapped_column(
        JSON,
        nullable=True,
    )

    # Relationships
    user: Mapped["UserDB"] = relationship("UserDB", back_populates="snippets")
    team: Mapped[Optional["TeamDB"]] = relationship("TeamDB", back_populates="snippets")
    tags: Mapped[List["TagDB"]] = relationship(
        "TagDB",
        secondary=snippet_tags,
        back_populates="snippets",
    )


class TagDB(Base):
    """Tag database model."""

    __tablename__ = "tags"

    name: Mapped[str] = mapped_column(String(50), index=True)
    color: Mapped[Optional[str]] = mapped_column(String(7), nullable=True)
    description: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    usage_count: Mapped[int] = mapped_column(Integer, default=0)

    # Relationships
    user: Mapped["UserDB"] = relationship("UserDB", back_populates="tags")
    snippets: Mapped[List["SnippetDB"]] = relationship(
        "SnippetDB",
        secondary=snippet_tags,
        back_populates="tags",
    )


class TeamDB(Base):
    """Team database model."""

    __tablename__ = "teams"

    name: Mapped[str] = mapped_column(String(100))
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    avatar_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    is_public: Mapped[bool] = mapped_column(Boolean, default=False)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"))

    # Relationships
    owner: Mapped["UserDB"] = relationship("UserDB", back_populates="owned_teams")
    members: Mapped[List["TeamMemberDB"]] = relationship(
        "TeamMemberDB",
        back_populates="team",
        cascade="all, delete-orphan",
    )
    snippets: Mapped[List["SnippetDB"]] = relationship(
        "SnippetDB",
        back_populates="team",
        cascade="all, delete-orphan",
    )


class TeamMemberDB(Base):
    """Team member database model."""

    __tablename__ = "team_members"

    team_id: Mapped[int] = mapped_column(ForeignKey("teams.id"), primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), primary_key=True)
    role: Mapped[str] = mapped_column(String(20), default="member")
    joined_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    # Relationships
    team: Mapped["TeamDB"] = relationship("TeamDB", back_populates="members")
    user: Mapped["UserDB"] = relationship("UserDB", back_populates="team_memberships")
