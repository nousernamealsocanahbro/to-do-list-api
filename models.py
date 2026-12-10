from typing import Optional
from sqlalchemy import func
from sqlalchemy.orm import mapped_column, Mapped, DeclarativeBase
from datetime import date

class Base(DeclarativeBase):
    pass
    
class Task(Base):
    __tablename__ = "tasks"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    task: Mapped[str]
    deadline: Mapped[Optional[date]]
    priority: Mapped[bool] = mapped_column(default=False)
    date_added: Mapped[date] = mapped_column(insert_default=func.current_date())
    done: Mapped[bool] = mapped_column(default=False)
    date_done: Mapped[Optional[date]]
