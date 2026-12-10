from fastapi import FastAPI,status,HTTPException
from database import Base,engine,SessionLocal
from models import Student
from schemas import StudentScheama
from exceptions import StudentNotFoundException,StudentAlreadyExistException,InvalidStudentDataException
from exceptions_handler import student_not_found_handler,student_already_exist_handler,invalid_student_data_handler,global_error_handler

app = FastAPI()

#Create Tables
Base.metadata.create_all(bind=engine)

#Register Exception handlers
app.add_exception_handler(StudentNotFoundException,student_not_found_handler)
app.add_exception_handler(StudentAlreadyExistException,student_already_exist_handler)
app.add_exception_handler(InvalidStudentDataException,invalid_student_data_handler)
app.add_exception_handler(Exception,global_error_handler)


@app.post("/students",status_code=status.HTTP_201_CREATED)
def add_student(student:StudentScheama):
    session = SessionLocal()
    existing_student = session.query(Student).filter(Student.id == student.id).first()
    if existing_student:
        raise StudentAlreadyExistException(student.id)
    if student.age<0:
        raise InvalidStudentDataException("Age must be greater than zero")
    
    new_student = Student(id=student.id,name=student.name,age=student.age,course=student.course)
    session.add(new_student)
    session.commit()
    session.refresh(new_student)
    session.close()
    return {"message":"student added successfully","data":new_student}

