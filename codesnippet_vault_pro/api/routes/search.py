"""Search API routes."""

from typing import List

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from codesnippet_vault_pro.db import get_db
from codesnippet_vault_pro.models.snippet import (
    Language,
    SnippetResponse,
    SnippetSearchQuery,
    SnippetSearchResult,
)
from codesnippet_vault_pro.services.ai_service import ai_service

router = APIRouter()


def get_current_user():
    """Get current user (mock)."""
    return {"id": 1, "username": "demo"}


@router.get("", response_model=List[SnippetResponse])
async def search_snippets(
    q: str = Query(..., min_length=1, max_length=500, description="Search query"),
    language: Language = Query(None, description="Filter by language"),
    tag: str = Query(None, description="Filter by tag"),
    semantic: bool = Query(True, description="Use semantic search"),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Search snippets.

    Args:
        q: Search query
        language: Filter by language
        tag: Filter by tag
        semantic: Use semantic search
        limit: Result limit
        offset: Result offset
        db: Database session
        current_user: Current user

    Returns:
        List of matching snippets
    """
    # Mock search results
    results = [
        SnippetResponse(
            id=1,
            title="Python Hello World",
            description="A simple Python hello world example",
            code="print('Hello, World!')",
            language=Language.PYTHON,
            tags=["python", "beginner", "hello-world"],
            is_public=True,
            is_favorite=False,
            user_id=current_user["id"],
            view_count=100,
            created_at="2024-01-01T00:00:00",
            updated_at="2024-01-01T00:00:00",
            username=current_user["username"],
            similarity_score=0.95,
        ),
        SnippetResponse(
            id=2,
            title="JavaScript Async Function",
            description="Async function example in JavaScript",
            code="async function fetchData() {\n    const response = await fetch('/api/data');\n    return response.json();\n}",
            language=Language.JAVASCRIPT,
            tags=["javascript", "async", "fetch"],
            is_public=True,
            is_favorite=True,
            user_id=current_user["id"],
            view_count=50,
            created_at="2024-01-02T00:00:00",
            updated_at="2024-01-02T00:00:00",
            username=current_user["username"],
            similarity_score=0.85,
        ),
    ]

    # Apply filters
    if language:
        results = [r for r in results if r.language == language]

    if tag:
        results = [r for r in results if tag.lower() in [t.lower() for t in r.tags]]

    return results[offset:offset + limit]


@router.post("/semantic", response_model=List[SnippetResponse])
async def semantic_search(
    query: SnippetSearchQuery,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Perform semantic search.

    Args:
        query: Search query
        db: Database session
        current_user: Current user

    Returns:
        List of semantically matching snippets
    """
    # Mock semantic search results
    results = [
        SnippetResponse(
            id=1,
            title="Python Hello World",
            description="A simple Python hello world example",
            code="print('Hello, World!')",
            language=Language.PYTHON,
            tags=["python", "beginner", "hello-world"],
            is_public=True,
            is_favorite=False,
            user_id=current_user["id"],
            view_count=100,
            created_at="2024-01-01T00:00:00",
            updated_at="2024-01-01T00:00:00",
            username=current_user["username"],
            similarity_score=0.92,
        ),
    ]

    return results


@router.get("/suggestions")
async def get_search_suggestions(
    q: str = Query(..., min_length=1, max_length=100),
    limit: int = Query(10, ge=1, le=20),
    current_user: dict = Depends(get_current_user),
):
    """Get search suggestions.

    Args:
        q: Partial query
        limit: Number of suggestions
        current_user: Current user

    Returns:
        List of search suggestions
    """
    # Mock suggestions
    suggestions = [
        {"text": f"{q} python", "type": "language"},
        {"text": f"{q} javascript", "type": "language"},
        {"text": f"{q} async", "type": "tag"},
        {"text": f"{q} function", "type": "tag"},
    ]
    return suggestions[:limit]


@router.get("/popular-tags")
def get_popular_tags(
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get popular tags.

    Args:
        limit: Number of tags
        db: Database session
        current_user: Current user

    Returns:
        List of popular tags
    """
    # Mock popular tags
    tags = [
        {"name": "python", "count": 150},
        {"name": "javascript", "count": 120},
        {"name": "async", "count": 80},
        {"name": "api", "count": 70},
        {"name": "database", "count": 60},
        {"name": "react", "count": 55},
        {"name": "typescript", "count": 50},
        {"name": "docker", "count": 45},
    ]
    return tags[:limit]


@router.get("/recent")
def get_recent_searches(
    limit: int = Query(10, ge=1, le=50),
    current_user: dict = Depends(get_current_user),
):
    """Get recent searches for user.

    Args:
        limit: Number of searches
        current_user: Current user

    Returns:
        List of recent searches
    """
    # Mock recent searches
    searches = [
        {"query": "python async", "timestamp": "2024-01-15T10:00:00"},
        {"query": "javascript fetch", "timestamp": "2024-01-15T09:30:00"},
        {"query": "sql join", "timestamp": "2024-01-14T16:00:00"},
    ]
    return searches[:limit]
