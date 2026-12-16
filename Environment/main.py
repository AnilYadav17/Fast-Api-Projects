from fastapi import FastAPI
from decouple import config

app = FastAPI()

@app.get('/')

def index():
    return {"message": config('DB_HOST')}