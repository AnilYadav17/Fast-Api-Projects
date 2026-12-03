from fastapi import FastAPI
app = FastAPI()

# @app.get("/")
# def get_students(city:str = "hyd"):
#     return {f"City is {city}"}

# def getStudents(active:bool = True):
#     return {f'active {active}'}

students = [{"id":1,"name":"Anil","age":20,"city":"Indore","course":"Python","salary":50000.345},
            {"id":2,"name":"Abhi","age":21,"city":"Dewas","course":"Java","salary":60000.34},
            {"id":3,"name":"Anu","age":18,"city":"Goa","course":"Python","salary":70000.2},
            {"id":4,"name":"Akash","age":22,"city":"Ujjain","course":"C++","salary":80000}]

@app.get("/students")
def getstudents():
    return{
        "students":students,
        "count":len(students),
        "message" : "Students details fetched successfully"
    }

@app.get("/students/city")
def getstudents(city:str,course:str):
    result = []
    for student in students:
        if student["city"] == city and student["course"] == course:
            result.append(student)
    return result



@app.get("/students/city")
def getstudents(city:str,course:str):
    result = []
    for student in students:
        if (student["city"].lower() == city.lower()) and (student["course"].lower() == course.lower()):
            result.append(student)
    return result



@app.get("/students/name")
def getstudents(name:str):
    result = []
    for student in students:
        if (student["name"].lower() == name.lower()):
            result.append(student)
    return result


@app.get("/students/sort")
def sort_students(order:str="asc"):
    if order=='asc':
        result = sorted(students,key=lambda x:x["name"])
        return result

    elif order=='desc':
        result = sorted(students,key=lambda x:x["name"],reverse=True)
        return result
    else:
        return {"message":"Invalid order parameter"}




@app.get("/students/salary")
def getstudents_bysalary(sort:str="asc"):
    if sort=='asc':
        result = sorted(students,key=lambda x:x["salary"])
        return result

    elif sort=='desc':
        result = sorted(students,key=lambda x:x["salary"],reverse=True)
        return result
    else:
        return {"message":"Invalid order parameter"}
    