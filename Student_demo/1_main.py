from fastapi import FastAPI
app = FastAPI()

@app.get('/')
def home():
    return "FastAPI is working"

@app.get("/students")
def students():
    return {"name":"Anil","age":21}

@app.get("/address")
def address():
    return {
        "id" : 1011,
        "name": "Anil",
        "address" : "Noida"
    }

print("Server Started ")