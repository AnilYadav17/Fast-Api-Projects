import dotenv
from sqlalchemy import create_engine, URL
from sqlalchemy.orm import sessionmaker,DeclarativeBase
from dotenv import load_dotenv
load_dotenv()
import os

url = URL.create(
    drivername = os.getenv("DRIVER_NAME"),
    username = os.getenv("DATABASE_USER"),
    password = os.getenv("DATABASE_PASS"),
    host = os.getenv("DATABASE_HOST"),
    port = int(os.getenv("DATABASE_PORT")),
    database = os.getenv("DATABASE_NAME")
)

engine = create_engine(url,echo=True)

sessionlocal = sessionmaker(bind = engine)

class Base(DeclarativeBase):
    pass


def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()
