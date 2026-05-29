"""Tag API routes."""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from codesnippet_vault_pro.db import get_db
from codesnippet_vault_pro.models.tag import Tag, TagCreate, TagResponse, TagStats

router = APIRouter()


def get_current_user():
    """Get current user (mock)."""
    return {"id": 1, "username": "demo"}


@router.get("", response_model=List[TagResponse])
def list_tags(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """List all tags for user.

    Args:
        skip: Skip N items
        limit: Limit results
        db: Database session
        current_user: Current user

    Returns:
        List of tags
    """
    # Mock implementation
    tags = [
        TagResponse(
            id=1,
            name="python",
            color="#3776ab",
            description="Python programming language",
            user_id=current_user["id"],
            usage_count=50,
            created_at="2024-01-01T00:00:00",
        ),
        TagResponse(
            id=2,
            name="javascript",
            color="#f7df1e",
            description="JavaScript programming language",
            user_id=current_user["id"],
            usage_count=40,
            created_at="2024-01-01T00:00:00",
        ),
        TagResponse(
            id=3,
            name="async",
            color="#61dafb",
            description="Asynchronous programming",
            user_id=current_user["id"],
            usage_count=25,
            created_at="2024-01-02T00:00:00",
        ),
    ]
    return tags


@router.post("", response_model=TagResponse, status_code=status.HTTP_201_CREATED)
def create_tag(
    tag: TagCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Create a new tag.

    Args:
        tag: Tag data
        db: Database session
        current_user: Current user

    Returns:
        Created tag
    """
    return TagResponse(
        id=4,
        name=tag.name,
        color=tag.color,
        description=tag.description,
        user_id=current_user["id"],
        usage_count=0,
        created_at="2024-01-15T00:00:00",
    )


@router.get("/{tag_id}", response_model=TagResponse)
def get_tag(
    tag_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get a tag by ID.

    Args:
        tag_id: Tag ID
        db: Database session
        current_user: Current user

    Returns:
        Tag details
    """
    if tag_id != 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tag not found",
        )

    return TagResponse(
        id=tag_id,
        name="python",
        color="#3776ab",
        description="Python programming language",
        user_id=current_user["id"],
        usage_count=50,
        created_at="2024-01-01T00:00:00",
    )


@router.put("/{tag_id}", response_model=TagResponse)
def update_tag(
    tag_id: int,
    tag_update: TagCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Update a tag.

    Args:
        tag_id: Tag ID
        tag_update: Update data
        db: Database session
        current_user: Current user

    Returns:
        Updated tag
    """
    if tag_id != 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tag not found",
        )

    return TagResponse(
        id=tag_id,
        name=tag_update.name,
        color=tag_update.color,
        description=tag_update.description,
        user_id=current_user["id"],
        usage_count=50,
        created_at="2024-01-01T00:00:00",
    )


@router.delete("/{tag_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_tag(
    tag_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Delete a tag.

    Args:
        tag_id: Tag ID
        db: Database session
        current_user: Current user
    """
    if tag_id != 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tag not found",
        )
    return None


@router.get("/{tag_id}/snippets")
def get_tag_snippets(
    tag_id: int,
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get snippets with a specific tag.

    Args:
        tag_id: Tag ID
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
            title="Python Example",
            description="A Python example",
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


@router.get("/stats/overview", response_model=TagStats)
def get_tag_stats(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get tag statistics.

    Args:
        db: Database session
        current_user: Current user

    Returns:
        Tag statistics
    """
    return TagStats(
        total_tags=25,
        most_used=[
            TagResponse(
                id=1,
                name="python",
                color="#3776ab",
                description="Python",
                user_id=current_user["id"],
                usage_count=50,
                created_at="2024-01-01T00:00:00",
            ),
        ],
        recently_created=[
            TagResponse(
                id=2,
                name="rust",
                color="#dea584",
                description="Rust",
                user_id=current_user["id"],
                usage_count=5,
                created_at="2024-01-15T00:00:00",
            ),
        ],
    )
