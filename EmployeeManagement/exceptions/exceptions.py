# 1. Department Not Found Exception
class DepartmentNotFoundException(Exception):
    def __init__(self, department_id: int):
        self.department_id = department_id

# 2. Department Already Exists Exception
class DepartmentAlreadyExistsException(Exception):
    def __init__(self, department_name: str):
        self.department_name = department_name

# 3. Employee Not Found Exception
class EmployeeNotFoundException(Exception):
    def __init__(self, employee_id: int):
        self.employee_id = employee_id

# 4. Invalid Employee Data Exception
class InvalidEmployeeDataException(Exception):
    def __init__(self, message: str):
        self.message = message

# 5. Invalid Department Exception
class InvalidDepartmentException(Exception):
    def __init__(self, department_id: int):
        self.department_id = department_id
