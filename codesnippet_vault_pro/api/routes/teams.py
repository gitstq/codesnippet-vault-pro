"""Team API routes."""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from codesnippet_vault_pro.db import get_db
from codesnippet_vault_pro.models.team import (
    Team,
    TeamCreate,
    TeamMember,
    TeamMemberAdd,
    TeamResponse,
    TeamStats,
    TeamUpdate,
)

router = APIRouter()


def get_current_user():
    """Get current user (mock)."""
    return {"id": 1, "username": "demo"}


@router.get("", response_model=List[TeamResponse])
def list_teams(
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """List teams for user.

    Args:
        skip: Skip N items
        limit: Limit results
        db: Database session
        current_user: Current user

    Returns:
        List of teams
    """
    return [
        TeamResponse(
            id=1,
            name="Development Team",
            description="Main development team",
            is_public=False,
            owner_id=current_user["id"],
            created_at="2024-01-01T00:00:00",
            updated_at="2024-01-01T00:00:00",
            member_count=5,
            snippet_count=100,
        ),
    ]


@router.post("", response_model=TeamResponse, status_code=status.HTTP_201_CREATED)
def create_team(
    team: TeamCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Create a new team.

    Args:
        team: Team data
        db: Database session
        current_user: Current user

    Returns:
        Created team
    """
    return TeamResponse(
        id=2,
        name=team.name,
        description=team.description,
        is_public=team.is_public,
        owner_id=current_user["id"],
        created_at="2024-01-15T00:00:00",
        updated_at="2024-01-15T00:00:00",
        member_count=1,
        snippet_count=0,
    )


@router.get("/{team_id}", response_model=TeamResponse)
def get_team(
    team_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get a team by ID.

    Args:
        team_id: Team ID
        db: Database session
        current_user: Current user

    Returns:
        Team details
    """
    if team_id != 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Team not found",
        )

    return TeamResponse(
        id=team_id,
        name="Development Team",
        description="Main development team",
        is_public=False,
        owner_id=current_user["id"],
        created_at="2024-01-01T00:00:00",
        updated_at="2024-01-01T00:00:00",
        member_count=5,
        snippet_count=100,
    )


@router.put("/{team_id}", response_model=TeamResponse)
def update_team(
    team_id: int,
    team_update: TeamUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Update a team.

    Args:
        team_id: Team ID
        team_update: Update data
        db: Database session
        current_user: Current user

    Returns:
        Updated team
    """
    if team_id != 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Team not found",
        )

    return TeamResponse(
        id=team_id,
        name=team_update.name or "Development Team",
        description=team_update.description,
        is_public=team_update.is_public if team_update.is_public is not None else False,
        owner_id=current_user["id"],
        created_at="2024-01-01T00:00:00",
        updated_at="2024-01-15T00:00:00",
        member_count=5,
        snippet_count=100,
    )


@router.delete("/{team_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_team(
    team_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Delete a team.

    Args:
        team_id: Team ID
        db: Database session
        current_user: Current user
    """
    if team_id != 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Team not found",
        )
    return None


@router.get("/{team_id}/members", response_model=List[TeamMember])
def list_team_members(
    team_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """List team members.

    Args:
        team_id: Team ID
        db: Database session
        current_user: Current user

    Returns:
        List of team members
    """
    return [
        TeamMember(
            id=1,
            team_id=team_id,
            user_id=current_user["id"],
            username=current_user["username"],
            role="owner",
            joined_at="2024-01-01T00:00:00",
        ),
        TeamMember(
            id=2,
            team_id=team_id,
            user_id=2,
            username="john_doe",
            role="member",
            joined_at="2024-01-02T00:00:00",
        ),
    ]


@router.post("/{team_id}/members", response_model=TeamMember)
def add_team_member(
    team_id: int,
    member: TeamMemberAdd,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Add a member to team.

    Args:
        team_id: Team ID
        member: Member data
        db: Database session
        current_user: Current user

    Returns:
        Added member
    """
    return TeamMember(
        id=3,
        team_id=team_id,
        user_id=member.user_id,
        username="new_member",
        role=member.role,
        joined_at="2024-01-15T00:00:00",
    )


@router.delete("/{team_id}/members/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_team_member(
    team_id: int,
    user_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Remove a member from team.

    Args:
        team_id: Team ID
        user_id: User ID to remove
        db: Database session
        current_user: Current user
    """
    return None


@router.get("/{team_id}/snippets")
def list_team_snippets(
    team_id: int,
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """List team snippets.

    Args:
        team_id: Team ID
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
            title="Team Snippet",
            description="A shared team snippet",
            code="# Team code here",
            language=Language.PYTHON,
            tags=["team", "shared"],
            is_public=False,
            is_favorite=False,
            user_id=current_user["id"],
            team_id=team_id,
            view_count=20,
            created_at="2024-01-01T00:00:00",
            updated_at="2024-01-01T00:00:00",
            username=current_user["username"],
            team_name="Development Team",
        )
    ]


@router.get("/stats/overview", response_model=TeamStats)
def get_team_stats(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get team statistics.

    Args:
        db: Database session
        current_user: Current user

    Returns:
        Team statistics
    """
    return TeamStats(
        total_teams=3,
        total_members=15,
        total_snippets=250,
        recent_activity=[
            {"type": "snippet_created", "team": "Development Team", "timestamp": "2024-01-15T10:00:00"},
            {"type": "member_joined", "team": "Design Team", "timestamp": "2024-01-14T15:00:00"},
        ],
    )
