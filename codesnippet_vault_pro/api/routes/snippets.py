"""Snippet API routes."""

from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from codesnippet_vault_pro.db import get_db
from codesnippet_vault_pro.models.snippet import (
    Language,
    Snippet,
    SnippetCreate,
    SnippetResponse,
    SnippetStats,
    SnippetUpdate,
)
from codesnippet_vault_pro.services.ai_service import ai_service

router = APIRouter()


# Mock current user for development
def get_current_user():
    """Get current user (mock)."""
    return {"id": 1, "username": "demo"}


@router.post(
    "",
    response_model=SnippetResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_snippet(
    snippet: SnippetCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Create a new snippet.

    Args:
        snippet: Snippet data
        db: Database session
        current_user: Current user

    Returns:
        Created snippet
    """
    # AI analysis
    analysis = await ai_service.analyze_code(snippet.code, snippet.language.value)

    # Create snippet (mock implementation)
    db_snippet = {
        "id": 1,
        "title": snippet.title,
        "description": analysis.get("description", snippet.description),
        "code": snippet.code,
        "language": snippet.language.value,
        "tags": snippet.tags or analysis.get("tags", []),
        "is_public": snippet.is_public,
        "is_favorite": snippet.is_favorite,
        "user_id": current_user["id"],
        "team_id": snippet.team_id,
        "metadata": snippet.metadata,
        "view_count": 0,
        "created_at": "2024-01-01T00:00:00",
        "updated_at": "2024-01-01T00:00:00",
    }

    return SnippetResponse(**db_snippet)


@router.get("", response_model=List[SnippetResponse])
def list_snippets(
    language: Optional[Language] = Query(None),
    tag: Optional[str] = Query(None),
    is_public: Optional[bool] = Query(None),
    is_favorite: Optional[bool] = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """List snippets with filters.

    Args:
        language: Filter by language
        tag: Filter by tag
        is_public: Filter by public status
        is_favorite: Filter by favorite status
        skip: Skip N items
        limit: Limit results
        db: Database session
        current_user: Current user

    Returns:
        List of snippets
    """
    # Mock implementation
    snippets = [
        SnippetResponse(
            id=1,
            title="Example Snippet",
            description="An example code snippet",
            code="print('Hello, World!')",
            language=Language.PYTHON,
            tags=["python", "example"],
            is_public=True,
            is_favorite=False,
            user_id=current_user["id"],
            view_count=10,
            created_at="2024-01-01T00:00:00",
            updated_at="2024-01-01T00:00:00",
            username=current_user["username"],
        )
    ]
    return snippets


@router.get("/{snippet_id}", response_model=SnippetResponse)
def get_snippet(
    snippet_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get a snippet by ID.

    Args:
        snippet_id: Snippet ID
        db: Database session
        current_user: Current user

    Returns:
        Snippet details
    """
    # Mock implementation
    if snippet_id != 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Snippet not found",
        )

    return SnippetResponse(
        id=snippet_id,
        title="Example Snippet",
        description="An example code snippet",
        code="print('Hello, World!')",
        language=Language.PYTHON,
        tags=["python", "example"],
        is_public=True,
        is_favorite=False,
        user_id=current_user["id"],
        view_count=10,
        created_at="2024-01-01T00:00:00",
        updated_at="2024-01-01T00:00:00",
        username=current_user["username"],
    )


@router.put("/{snippet_id}", response_model=SnippetResponse)
async def update_snippet(
    snippet_id: int,
    snippet_update: SnippetUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Update a snippet.

    Args:
        snippet_id: Snippet ID
        snippet_update: Update data
        db: Database session
        current_user: Current user

    Returns:
        Updated snippet
    """
    if snippet_id != 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Snippet not found",
        )

    return SnippetResponse(
        id=snippet_id,
        title=snippet_update.title or "Updated Snippet",
        description=snippet_update.description,
        code=snippet_update.code or "print('Updated!')",
        language=snippet_update.language or Language.PYTHON,
        tags=snippet_update.tags or ["python"],
        is_public=snippet_update.is_public if snippet_update.is_public is not None else True,
        is_favorite=snippet_update.is_favorite if snippet_update.is_favorite is not None else False,
        user_id=current_user["id"],
        view_count=10,
        created_at="2024-01-01T00:00:00",
        updated_at="2024-01-02T00:00:00",
        username=current_user["username"],
    )


@router.delete("/{snippet_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_snippet(
    snippet_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Delete a snippet.

    Args:
        snippet_id: Snippet ID
        db: Database session
        current_user: Current user
    """
    if snippet_id != 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Snippet not found",
        )
    return None


@router.get("/{snippet_id}/stats", response_model=dict)
def get_snippet_stats(
    snippet_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get snippet statistics.

    Args:
        snippet_id: Snippet ID
        db: Database session
        current_user: Current user

    Returns:
        Snippet statistics
    """
    return {
        "view_count": 100,
        "favorite_count": 10,
        "share_count": 5,
    }


@router.post("/{snippet_id}/favorite", response_model=SnippetResponse)
def toggle_favorite(
    snippet_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Toggle favorite status.

    Args:
        snippet_id: Snippet ID
        db: Database session
        current_user: Current user

    Returns:
        Updated snippet
    """
    return SnippetResponse(
        id=snippet_id,
        title="Example Snippet",
        description="An example code snippet",
        code="print('Hello, World!')",
        language=Language.PYTHON,
        tags=["python", "example"],
        is_public=True,
        is_favorite=True,
        user_id=current_user["id"],
        view_count=10,
        created_at="2024-01-01T00:00:00",
        updated_at="2024-01-02T00:00:00",
        username=current_user["username"],
    )
