from typing import Annotated

from fastapi import APIRouter, Depends, Query
from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.api.v1.routes.auth import get_current_user
from app.db.session import get_db
from app.models import ActivityEvent, User
from app.modules.activity.service import EVENT_TITLES
from app.schemas.activity import ActivityEventResponse, ActivityPageResponse

router = APIRouter(prefix="/activity")


@router.get("", response_model=ActivityPageResponse)
def list_activity(
    limit: Annotated[int, Query(ge=1, le=100)] = 50,
    offset: Annotated[int, Query(ge=0)] = 0,
    search: Annotated[str | None, Query(max_length=255)] = None,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ActivityPageResponse:
    statement = select(ActivityEvent).where(ActivityEvent.user_id == user.id)
    count_statement = (
        select(func.count()).select_from(ActivityEvent).where(ActivityEvent.user_id == user.id)
    )
    if search and search.strip():
        pattern = f"%{search.strip()}%"
        matching_types = [
            event_type
            for event_type, title in EVENT_TITLES.items()
            if search.strip().casefold() in title.casefold()
        ]
        match = or_(
            ActivityEvent.document_name.ilike(pattern),
            ActivityEvent.event_type.in_(matching_types),
        )
        statement = statement.where(match)
        count_statement = count_statement.where(match)

    events = db.scalars(
        statement.order_by(ActivityEvent.created_at.desc(), ActivityEvent.id.desc())
        .offset(offset)
        .limit(limit)
    ).all()
    items = [
        ActivityEventResponse(
            id=event.id,
            document_id=event.document_id,
            document_name=event.document_name,
            event_type=event.event_type,
            title=EVENT_TITLES[event.event_type],
            created_at=event.created_at,
        )
        for event in events
    ]
    return ActivityPageResponse(
        items=items,
        limit=limit,
        offset=offset,
        total=db.scalar(count_statement) or 0,
    )
