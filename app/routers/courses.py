from fastapi import APIRouter

router = APIRouter()

@router.get("/{course_id}")
async def read_course(course_id: int) -> dict[str, int]:
    return {"course_id": course_id}
