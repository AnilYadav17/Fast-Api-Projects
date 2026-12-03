from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

class Student(BaseModel):
    id: int
    name: str
    age: int
    course: str

students = []

@app.post("/students")
def add_Student(student: Student):
    students.append(student)
    return {"message": "Student added successfully", "student": student}

@app.get("/students")
def get_all_students():
    return {
        "count": len(students),
        "students": students
    }


@app.put("/students/{student_id}")
def update_student(student_id:int, updated_student:Student):
    for student in students:
        if student.id == student_id:
            student.name = updated_student.name
            student.age = updated_student.age
            student.course = updated_student.course
            return {"message": "Student updated successfully", "student": student}
    return {"message": "Student not found"}


@app.delete("/students/{student_id}")
def delete_student(student_id:int):
    for student in students:
        if student.id == student_id:
            students.remove(student)
            return {"message": "Student deleted successfully"}
    return {"message": "Student not found"}