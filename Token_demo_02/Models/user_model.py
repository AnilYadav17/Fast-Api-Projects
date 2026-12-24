from Database.database import Base
from sqlalchemy import Integer, String
from sqlalchemy.orm import mapped_column,Mapped,relationship

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String(100),nullable=False,unique=True)
    password: Mapped[str] = mapped_column(String(255),nullable=False)
    role: Mapped[str] = mapped_column(String(20),nullable=False,default="user")
    posts: Mapped[list["Post"]] = relationship("Post",back_populates="user",cascade="all,delete-orphan")
