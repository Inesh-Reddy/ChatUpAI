from __future__ import annotations

from fastapi import APIRouter, Query

from chatup.schemas import MemoryListResponse

router = APIRouter(prefix="/api/memory", tags=["memory"])


@router.get("", response_model=MemoryListResponse)
def list_memory(
    user_id: str = Query(default="", description="Temporary user identifier"),
) -> MemoryListResponse:
    _ = user_id
    return MemoryListResponse()
