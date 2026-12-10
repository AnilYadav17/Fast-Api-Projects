from fastapi import Request
from fastapi.responses import JSONResponse
from exceptions import StudentNotFoundException,StudentAlreadyExistException,InvalidStudentDataException

def student_not_found_handler(request: Request,exc: StudentNotFoundException):
    return JSONResponse(status_code=404,content="Student Not Found!")


def student_already_exist_handler(request: Request,exc: StudentAlreadyExistException):
    return JSONResponse(status_code=409,content="Student Already Exists!")


def invalid_student_data_handler(request: Request,exc: InvalidStudentDataException):
    return JSONResponse(status_code=400,content=exc.message)

def global_error_handler(request:Request,exc:Exception):
    return JSONResponse(status_code=500,content="Something went wrong!")

