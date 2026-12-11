from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,DeclarativeBase

url = "mysql+pymysql://orm_user:Anil%4012345@localhost:3306/student_Pydantic"
engine = create_engine(url,echo=True)
SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

        