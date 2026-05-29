"""User API routes."""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from codesnippet_vault_pro.db import get_db
from codesnippet_vault_pro.models.user import (
    User,
    UserResponse,
    UserUpdate,
    UserPasswordUpdate,
)

router = APIRouter()


def get_current_user():
    """Get current user (mock)."""
    return {"id": 1, "username": "demo"}


@router.get("", response_model=List[UserResponse])
def list_users(
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """List users.

    Args:
        skip: Skip N items
        limit: Limit results
        db: Database session
        current_user: Current user

    Returns:
        List of users
    """
    return [
        UserResponse(
            id=1,
            username="demo",
            email="demo@example.com",
            full_name="Demo User",
            bio="A demo user",
            avatar_url=None,
            is_active=True,
            role="user",
            created_at="2024-01-01T00:00:00",
            updated_at="2024-01-01T00:00:00",
            snippet_count=10,
            team_count=2,
        ),
    ]


@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get a user by ID.

    Args:
        user_id: User ID
        db: Database session
        current_user: Current user

    Returns:
        User details
    """
    if user_id != 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    return UserResponse(
        id=user_id,
        username="demo",
        email="demo@example.com",
        full_name="Demo User",
        bio="A demo user",
        avatar_url=None,
        is_active=True,
        role="user",
        created_at="2024-01-01T00:00:00",
        updated_at="2024-01-01T00:00:00",
        snippet_count=10,
        team_count=2,
    )


@router.put("/me", response_model=UserResponse)
def update_me(
    user_update: UserUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Update current user.

    Args:
        user_update: Update data
        db: Database session
        current_user: Current user

    Returns:
        Updated user
    """
    return UserResponse(
        id=current_user["id"],
        username=current_user["username"],
        email="demo@example.com",
        full_name=user_update.full_name or "Demo User",
        bio=user_update.bio,
        avatar_url=user_update.avatar_url,
        is_active=user_update.is_active if user_update.is_active is not None else True,
        role="user",
        created_at="2024-01-01T00:00:00",
        updated_at="2024-01-15T00:00:00",
        snippet_count=10,
        team_count=2,
    )


@router.put("/me/password")
def update_password(
    password_update: UserPasswordUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Update current user password.

    Args:
        password_update: Password update data
        db: Database session
        current_user: Current user

    Returns:
        Success message
    """
    return {"message": "Password updated successfully"}


@router.get("/me/stats")
def get_my_stats(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get current user statistics.

    Args:
        db: Database session
        current_user: Current user

    Returns:
        User statistics
    """
    return {
        "total_snippets": 50,
        "public_snippets": 20,
        "favorite_snippets": 10,
        "total_teams": 3,
        "total_tags": 25,
        "language_distribution": {
            "python": 20,
            "javascript": 15,
            "typescript": 10,
            "go": 5,
        },
        "recent_activity": [
            {"type": "snippet_created", "timestamp": "2024-01-15T10:00:00"},
            {"type": "snippet_updated", "timestamp": "2024-01-14T16:00:00"},
        ],
    }


@router.get("/me/snippets")
def get_my_snippets(
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get current user snippets.

    Args:
        skip: Skip N items
        limit: Limit results
        db: Database session
        current_user: Current user

    Returns:
        List of snippets
    """
    from codesnippet_vault_pro.models.snippet import Language, SnippetResponse

    return [
        SnippetResponse(
            id=1,
            title="My Snippet",
            description="One of my snippets",
            code="print('Hello')",
            language=Language.PYTHON,
            tags=["python"],
            is_public=True,
            is_favorite=False,
            user_id=current_user["id"],
            view_count=10,
            created_at="2024-01-01T00:00:00",
            updated_at="2024-01-01T00:00:00",
            username=current_user["username"],
        )
    ]
