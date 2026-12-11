from fastapi import APIRouter

router = APIRouter(prefix="/course")

@router.get("/")
def read_courses():
    return {
        "message":"Display all courses"
    }

@router.post("/")
def create_course():
    return {
        "message":"new course created"
    }

@router.get("/{course_id}")
def read_course(course_id:int):
    return {
        "message":f"display one course {course_id}"
    }