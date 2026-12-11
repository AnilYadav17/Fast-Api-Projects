from pydantic import BaseModel

class StudentScheama(BaseModel):
    id : int
    name : str
    age : int
    course : str
