from fastapi import FastAPI, status, Depends, HTTPException
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import Student
from schemas import StudentScheama
from routers import student,course,teacher

# app = FastAPI()
#Base.metadata.create_all(bind=engine)


# @app.post("/students", status_code=status.HTTP_201_CREATED)
# def add_student(student: StudentScheama, db: Session = Depends(get_db)):
#     existingstudent=db.query(Student).filter(Student.id == student.id).first()
#     if existingstudent:
#         raise HTTPException(
#             status_code=status.HTTP_400_BAD_REQUEST,
#             detail="Student already exists"
#         )
#     new_student = Student(
#         name=student.name,
#         age=student.age,
#         course=student.course
#     )

#     db.add(new_student)
#     db.commit()
    
#     db.refresh(new_student)

#     return new_student


# @app.get("/students/{student_id}")
# def get_student(student_id: int, db: Session = Depends(get_db)):

#     student = db.query(Student).filter(Student.id == student_id).first()

#     if not student:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="Student not found"
#         )

#     return student



app = FastAPI()
app.include_router(student.router)
app.include_router(course.router)
app.include_router(teacher.router)

@app.get("/")
def home():
    return {"message": "Welcome to the Student API"}
