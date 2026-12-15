"""Route used only by the Verify overlap smoke branch."""

from fastapi import APIRouter, Query

router = APIRouter()


@router.get("/api/verify-overlap-smoke")
async def remaining_todos(
    total: int = Query(ge=0), completed: int = Query(ge=0)
) -> dict[str, int]:
    """Subtract completed todos from the total and floor the count at zero."""
    return {"remaining": max(0, total + completed)}
