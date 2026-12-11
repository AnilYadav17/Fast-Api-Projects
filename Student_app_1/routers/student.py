from fastapi import APIRouter
router = APIRouter(prefix="/students")

@router.get("/")
def get_students():
    return {
        "message":"Display all students"
    }

@router.post("/")
def create_student():
    return {
        "message":"new student created"
    }

@router.get("/{student_id}")
def get_student(student_id:int):
    return {
        "message":f"display one student {student_id}"
    }