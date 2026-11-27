from __future__ import annotations

from fastapi import APIRouter, Query

from chatup.schemas import Messageresponse

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.get("/{thread_id}/messages", response_model=Messageresponse)
def list_thread_messages(
    thread_id: str,
    user_id: str = Query(default="", description="Temporary user identifier"),
) -> Messageresponse:
    _ = user_id
    return Messageresponse(thread_id=thread_id)
