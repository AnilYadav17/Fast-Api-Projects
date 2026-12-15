from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Database URL (Make sure the 'employee_db' database exists in MySQL)
DATABASE_URL = "mysql+pymysql://orm_user:Anil%4012345@localhost:3306/employee_db"

# Create Engine
engine = create_engine(
    DATABASE_URL,
    echo=True
)

# Create Session Factory
SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)

# Base Class
class Base(DeclarativeBase):
    pass

# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
