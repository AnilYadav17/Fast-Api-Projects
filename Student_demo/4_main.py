from fastapi import FastAPI,Body
app = FastAPI()


@app.post("/students")
def add_student(name:str=Body(),age:int=Body()):
    return {"name":name,"age":age,"message":"Student added succesfully"}