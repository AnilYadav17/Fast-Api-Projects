from fastapi import FastAPI,status,HTTPException
from database import Base,engine,SessionLocal
from models import Student
from schemas import StudentScheama

app = FastAPI()

@app.post("/students",status_code=status.HTTP_201_CREATED)
def add_student(student:StudentScheama):
    session = SessionLocal()
    existing_student = session.query(Student).filter(Student.id == student.id).first()
    if existing_student:
        session.close()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="student already exists")
    new_student = Student(id=student.id,name=student.name,age=student.age,course=student.course)
    session.add(new_student)
    session.commit()
    session.refresh(new_student)
    session.close()
    return {"message":"student added successfully","data":new_student}



@app.get("/students/{student_id}",status_code=status.HTTP_200_OK)
def get_student_by_id(student_id:int):
    session = SessionLocal()
    student = session.query(Student).filter(Student.id == student_id).first()
    session.close()
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="student not found")
    return {"message":"student found successfully","data":student}



@app.delete("/students/{student_id}",status_code=status.HTTP_404_NOT_FOUND)
def delete_student(student_id:int):
    session = SessionLocal()
    student = session.query(Student).filter(Student.id == student_id).first()
    session.close()
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="student not found")
    return {"message":"student deleted successfully","data":student}


@app.put("/students/{student_id}",status_code=status.HTTP_404_NOT_FOUND)
def update_student_by_id(student: StudentScheama,student_id:int):
    session = SessionLocal()
    student = session.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="student not found")
    student.name = Student.name
    student.age = Student.age
    student.course = Student.course
    session.close()
    return {"message":"student updated successfully","data":student}