class DepartmentNotFoundException(Exception):
    def __init__(self, department_id:int):
        self.department_id=department_id

class DepartmentNameAlreadyExistException(Exception):
    def __init__(self, department_name:str):
        self.department_name=department_name

class EmployeeNotFoundException(Exception):
    def __init__(self, empolyee_id:int):
        self.empolyee_id=empolyee_id

class EmployeeAlreadyExistException(Exception):
    def __init__(self, empolyee_name:str):
        self.empolyee_name=empolyee_name