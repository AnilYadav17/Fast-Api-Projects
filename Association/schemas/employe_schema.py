from pydantic import BaseModel

class EmployeeCreate(BaseModel):
    employee_name :str
    salary: float
    department_id: int

class EmployeeUpdate(BaseModel):
    employee_id: int
    employee_name:str
    salary: float
    department_id: int

class EmployeeResponse(EmployeeCreate):
    employee_id: int
    employee_name:str
    salary: float
    department_id: int
    