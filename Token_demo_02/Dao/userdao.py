from sqlalchemy.orm import Session
from Models.user_model import User

class UserDao:
    def __init__(self,db: Session):
        self.db = db


    def create(self,userdata):
        user = User()
        user.username = userdata.username
        user.password = userdata.password

        self.db.add(user)
        self.db.flush()
        return user

    def getbyname(self,username):
        existing = self.db.query(User).filter(User.username == username).first()
        return existing
