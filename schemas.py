from typing import Optional
from sqlalchemy import Integer, String, Boolean, Date
from sqlalchemy.orm import mapped_column, Mapped, DeclarativeBase
from datetime import date

class Base(DeclarativeBase):
    pass
    
class Task(Base):
    __tablename__ = "tasks"
    
    id = mapped_column(Integer, primary_key=True)
    task = mapped_column(String(255))
    deadline = mapped_column(Date, nullable=True)
    priority = mapped_column(Boolean, default=False)
    done = mapped_column(Boolean, default=False)
    date_done = mapped_column(Date, nullable=True)