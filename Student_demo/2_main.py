from fastapi import FastAPI

app = FastAPI()

# @app.get("/students")
# def get_students():
#     return {"Students": "Anil", "Age": 21, "Course": "Computer Science"}

# @app.post("/students")
# def add_students():
#     return {"Message": "Student added successfully"}

# @app.put("/students/{student_id}")
# def update_students(student_id: int):
#     return {"Message": "Student updated successfully"}

# @app.patch("/students/{student_id}")
# def update_students(student_id: int):
#     return {"Message": "Student updated successfully"}

# @app.delete("/students/{student_id}")
# def delete_students(student_id: int):
#     return {"Message": "Student deleted successfully"}

# @app.put("/students/{student_id}")
# def update_students(student_id: int):
#     return {"Message": "Student updated successfully"}

# @app.patch("/students/{student_id}")
# def update_students(student_id: int):
#     return {"Message": "Student updated successfully"}

# @app.delete("/students/{student_id}")
# def delete_students(student_id: int):
#     return {"Message": "Student deleted successfully"}


# @app.get("/students/{student_id}")
# def get_Students(student_id: int):
#     return {"Student ID": student_id}

# @app.get("/students/{student_id}/{course_id}")
# def get_Students_Name(student_id: int, course_id: int):
#     return {"Student ID": student_id, "Course ID": course_id, "message":"Student name retrieved successfully"}

# @app.get("/students")
# def get_students(city: str):
#     return {
#         "message" : f"Student from {city} retrieved successfully"
#     }

@app.get("/students")
def get_students_by_course(city: str, course: str):
    return {
        "message" : f"Student from {city}, in {course} retrieved successfully"
    }

