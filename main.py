from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session
from models import Task
from schemas import TaskCreate, TaskResponse
from database import SessionLocal

app = FastAPI()

def get_session():
    session = SessionLocal()
    
    try:
        yield session
    finally:
        session.close()

@app.get("/")
def root():
    return {"message": "running"}

@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks(prioritized: bool = False, session: Session = Depends(get_session)):
    if prioritized:
        tasks = session.scalars(select(Task).where(Task.priority == True)).all()
    else:
        tasks = session.scalars(select(Task)).all()
        
    return tasks 

@app.post("/tasks", response_model=TaskResponse)
def create_task(task: TaskCreate, session: Session = Depends(get_session)):
    db_task = Task(**task.model_dump())
    
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    
    return db_task

@app.put("tasks", response_model=TaskResponse)
def update_task(task_id: int, task: TaskCreate, session: Session = Depends(get_session)):
    db_task = session.scalar(select(Task).where(Task.id == task_id))
    
    if not db_task:
        raise HTTPException(status_code=404, detail="No task found with this id")
        
    for key, value in task.model_dump().items():
        setattr(db_task, key, value)
        
    session.commit()
    session.refresh(db_task)
    
    return db_task
    
@app.delete("/tasks")
def remove_task(task_id: int, session: Session = Depends(get_session)):
    db_task = session.scalar(select(Task).where(Task.id == task_id))
    
    if not db_task:
        raise HTTPException(status_code=404, detail="No task found with this id")
    
    session.delete(db_task)
    session.commit()
    
    return {"message": "Task successfully deleted."}