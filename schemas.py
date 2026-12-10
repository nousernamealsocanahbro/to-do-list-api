from pydantic import BaseModel, ConfigDict
from datetime import date

class TaskCreate(BaseModel):
    task:str
    deadline:date | None = None
    priority:bool = False
    done:bool = False
    date_done:date | None = None

class TaskResponse(TaskCreate):
    id:int
    date_added: date | None = None
    model_config = ConfigDict(from_attributes=True)