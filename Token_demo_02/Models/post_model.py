from datetime import date, datetime
from Database.database import Base
from sqlalchemy import String,Integer,Date,ForeignKey
from sqlalchemy.orm import Mapped,mapped_column,relationship

class Post(Base):
    __tablename__ =  "posts"
    id: Mapped [int] =  mapped_column(Integer, primary_key=True,index=True)
    title: Mapped[str] = mapped_column(String(100),nullable=False)
    description: Mapped[str] = mapped_column(String(100))
    upload_date: Mapped[date] = mapped_column(Date,default=datetime.today())
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user:Mapped["User"] = relationship("User",back_populates="posts")
