from fastapi import APIRouter
router = APIRouter(prefix="/teacher")

@router.get("/")
def get_teachers():
    return {"message" : "All teachers displayed"}


@router.get("/{teacher_id}")
def get_by_id(teacher_id :int):
    return {"message":f"Teacher with {teacher_id} id"}


@router.post("/")
def create_teacher():
    return {
        "message" : "Teacher created successfully"
    }