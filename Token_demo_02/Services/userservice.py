from sqlalchemy.orm import Session
from Dao.userdao import UserDao
from Exceptions.exceptions import UserAlreadyExistsException,UserNotFoundException

class UserService:
    def __init__(self,db: Session):
        self.db = db
        self.userdao = UserDao(db)
    
    def create_user(self,userdata):
            existing = self.userdao.getbyname(userdata.username)
            if existing:
                raise UserAlreadyExistsException(userdata.username)
            user = self.userdao.create(userdata)
            self.db.commit()
            self.db.refresh(user)
            return user
