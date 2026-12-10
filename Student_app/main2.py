from fastapi import FastAPI
from database import Base,engine,SessionLocal
from models import Student
from schemas import StudentScheama
from sqlalchemy import and_, or_, asc, desc
app = FastAPI()

# Base.metadata.create_all(engine)

@app.post("/students")
def add_student(student: StudentScheama):
    session = SessionLocal()
    new_student = Student(id=student.id,name=student.name,age=student.age,course=student.course)
    session.add(new_student)
    session.commit()
    session.refresh()
    session.close()
    return {"message":"student added successfully","data":new_student}



@app.get("/students")
def get_all_students():
    session=SessionLocal()
    all_students=session.query(Student).all()
    session.close()
    return {"message":"students fetched successfully","data":all_students}



@app.get("/students/{id}")
def get_student_by_id(id:int):
    session=SessionLocal()
    student=session.query(Student).filter(Student.id==id).first()
    session.close()
    return {"message":"student fetched successfully","data":student}

@app.put("/students/{student_id}")
def update_student(student_id:int,student:StudentScheama):
    session=SessionLocal()
    existing_student=session.query(Student).filter(Student.id==student_id).first()
    if not existing_student:
        return {"message":"student not found","data":None}
    else:
        existing_student.name=student.name
        existing_student.age=student.age
        existing_student.course=student.course
        session.commit()
        session.refresh(existing_student)
        session.close()
        return {"message":"student updated successfully",
        "id":existing_student.id,
        "name":existing_student.name,
        "age":existing_student.age,
        "course":existing_student.course
        }

@app.delete("/students/{student_id}")
def delete_student(student_id:int):
    session=SessionLocal()
    student=session.query(Student).filter(Student.id==student_id).first()
    if not student:
        return {"message":"student not found","data":None}
    else:
        session.delete(student)
        session.commit()
        session.close()
        return {"message":"student deleted successfully","id":student_id}


@app.delete("/students/{student_id}")
def delete_student(student_id:int):
    session=SessionLocal()
    student=session.query(Student).filter(Student.id==student_id).first()
    if not student:
        return {"message":"student not found","data":None}
    else:
        session.delete(student)
        session.commit()
        session.close()
        return {"message":"student deleted successfully","id":student_id}

@app.get("/students/search/")
def search_student_by_name(name:str):
    session=SessionLocal()
    students=session.query(Student).filter(Student.name==name).all()
    session.close()
    return {"message":"student fetched successfully","data":students}


@app.get("/students/search1/")
def search_student_by_name(name:str):
    session=SessionLocal()
    students=session.query(Student).filter(Student.name.like("%" + name + "%")).all()
    session.close()
    return {"message":"student fetched successfully","data":students}

# in the above example do it for search by age, course
# find students whose age is greater than the given age.
# find students whose age is less than the given age.
# find students whose age is between given two values.
# find students whose age is greater than 18 and course is JAVA.
# find students whose course is JAVA or PYTHON.
# find students belongs to any course in the given list: 
# find students who are not enrolled in JAVA or PYTHON.
# Give all the students in acsending order of their name.


@app.get("/students/Searchbyageorcourse/")
def search_student_by_age_or_course(age:int,course:str):
    session=SessionLocal()
    students = session.query(Student).filter(Student.age==age or Student.course==course).all()
    session.close()
    return {"message":"student fetched successfully","data":students}



@app.get("/students/Greaterthanage/")
def search_student_by_greater_than_age(age:int):
    session=SessionLocal()
    students = session.query(Student).filter(Student.age>age).all()
    session.close()
    return {"message":"student fetched successfully","data":students}


@app.get("/students/Lessthanage/")
def search_student_by_less_than_age(age:int):
    session = SessionLocal()
    students = session.query(Student).filter(Student.age<age).all()
    session.close()
    return {"message":"student fetched successfully","data":students}


@app.get("/students/betweenage/")
def search_student_by_between_age(age1:int,age2:int):
    session=SessionLocal()
    students = session.query(Student).filter(Student.age>=age1 and Student.age<=age2).all()
    session.close()
    return {"message":"student fetched successfully","data":students}


@app.get("/students/greaterthanandjava/")
def get_students_greaterthanageandjava(age:int):
    session=SessionLocal()
    students = session.query(Student).filter(Student.age>age or Student.course=="JAVA").all()
    session.close()
    return {"message":"student fetched successfully","data":students}





# 1. Find students whose age is greater than 18 AND course is JAVA
@app.get("/students/greaterthanandjava/")
def get_students_greaterthanageandjava(age: int):
    session = SessionLocal()
    students = session.query(Student).filter(
        and_(Student.age > age, Student.course == "JAVA")
    ).all()
    session.close()
    return {"message": "students fetched successfully", "data": students}


# 2. Find students whose course is JAVA OR PYTHON
@app.get("/students/java-or-python/")
def search_students_by_course():
    session = SessionLocal()
    students = session.query(Student).filter(
        or_(Student.course == "JAVA", Student.course == "PYTHON")
    ).all()
    session.close()
    return {"message": "students fetched successfully", "data": students}


# 3. Find students belonging to any course in the given list
@app.get("/students/course-list/")
def search_students_by_course_list(courses: list[str]):
    session = SessionLocal()
    students = session.query(Student).filter(
        Student.course.in_(courses)
    ).all()
    session.close()
    return {"message": "students fetched successfully", "data": students}


# 4. Find students who are NOT enrolled in JAVA or PYTHON
@app.get("/students/exclude-course/")
def search_students_excluding_courses():
    session = SessionLocal()
    students = session.query(Student).filter(
        Student.course.notin_(["JAVA", "PYTHON"])
    ).all()
    session.close()
    return {"message": "students fetched successfully", "data": students}


# 5. Get all students in ascending order of their names
@app.get("/students/sort-ascending/")
def sort_students_by_name_ascending():
    session = SessionLocal()
    students = session.query(Student).order_by(
        asc(Student.name)
    ).all()
    session.close()
    return {"message": "students fetched successfully", "data": students}


# 6. Get all students in descending order of their names
@app.get("/students/sort-descending/")
def sort_students_by_name_descending():
    session = SessionLocal()
    students = session.query(Student).order_by(
        desc(Student.name)
    ).all()
    session.close()
    return {"message": "students fetched successfully", "data": students}


# 7. Find students whose age is between two given values
@app.get("/students/between-age/")
def search_students_between_age(age1: int, age2: int):
    session = SessionLocal()
    students = session.query(Student).filter(
        Student.age.between(age1, age2)
    ).all()
    session.close()
    return {"message": "students fetched successfully", "data": students}


# 8. Find students whose age is between 18 and 25 AND course is PYTHON
@app.get("/students/age-course/")
def search_students_by_age_and_course():
    session = SessionLocal()
    students = session.query(Student).filter(
        and_(
            Student.age.between(18, 25),
            Student.course == "PYTHON"
        )
    ).all()
    session.close()
    return {"message": "students fetched successfully", "data": students}


# 9. Find students whose name starts with A
@app.get("/students/name-starts-with/")
def search_students_name_starts_with(letter: str):
    session = SessionLocal()
    students = session.query(Student).filter(
        Student.name.like(letter + "%")
    ).all()
    session.close()
    return {"message": "students fetched successfully", "data": students}


# 10. Find students whose name ends with A
@app.get("/students/name-ends-with/")
def search_students_name_ends_with(letter: str):
    session = SessionLocal()
    students = session.query(Student).filter(
        Student.name.like("%" + letter)
    ).all()
    session.close()
    return {"message": "students fetched successfully", "data": students}


# 11. Find students whose age is NOT equal to the given age
@app.get("/students/not-equal-age/")
def search_students_not_equal_age(age: int):
    session = SessionLocal()
    students = session.query(Student).filter(
        Student.age != age
    ).all()
    session.close()
    return {"message": "students fetched successfully", "data": students}


# 12. Find the oldest student
@app.get("/students/oldest/")
def get_oldest_student():
    session = SessionLocal()
    student = session.query(Student).order_by(
        desc(Student.age)
    ).first()
    session.close()
    return {"message": "oldest student fetched successfully", "data": student}


# 13. Find the youngest student
@app.get("/students/youngest/")
def get_youngest_student():
    session = SessionLocal()
    student = session.query(Student).order_by(
        asc(Student.age)
    ).first()
    session.close()
    return {"message": "youngest student fetched successfully", "data": student}


# 14. Search students by exact course name
@app.get("/students/search-by-course/")
def search_students_by_course_name(course: str):
    session = SessionLocal()
    students = session.query(Student).filter(
        Student.course == course
    ).all()
    session.close()
    return {"message": "students fetched successfully", "data": students}


# 15. Search students by partial course name
@app.get("/students/search-course-like/")
def search_students_by_partial_course(course: str):
    session = SessionLocal()
    students = session.query(Student).filter(
        Student.course.like("%" + course + "%")
    ).all()
    session.close()
    return {"message": "students fetched successfully", "data": students}





