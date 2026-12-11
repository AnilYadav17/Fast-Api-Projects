from fastapi import FastAPI, status, Depends, HTTPException
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import Student
from schemas import StudentScheama,StudentResponce


app = FastAPI()
Base.metadata.create_all(bind=engine)


@app.post("/students", status_code=status.HTTP_201_CREATED,response_model=StudentResponce)
def add_student(student: StudentScheama, db: Session = Depends(get_db)):
    existing_student = db.query(Student).filter(Student.id == student.id).first()
    if existing_student:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Student already exists"
        )
    new_student = Student(
        name=student.name,
        age=student.age,
        course=student.course
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student


@app.get("/students/{student_id}", status_code=status.HTTP_200_OK,response_model=StudentResponce)
def get_student(student_id:int, db:Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    return student


@app.get("/students",response_model=list[StudentResponce])
def get_all(db:Session = Depends(get_db)):
    students = db.query(Student).all()
    return students


@app.put("students/{student_id}",response_model=StudentResponce)
def update_by_id(student_id:int,student:StudentScheama,db:Session = Depends(get_db)):
    existing_student = db.query(Student).filter(Student.id == student_id).first()
    if not existing_student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    existing_student.name = student.name
    existing_student.age = student.age
    existing_student.course = student.course
    db.commit()
    db.refresh(existing_student)
    return existing_student
