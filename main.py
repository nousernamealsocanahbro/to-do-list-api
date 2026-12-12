from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy import select, and_
from sqlalchemy.orm import Session
from schemas import Task
from models import TaskCreate, TaskResponse
from database import SessionLocal

tags_metadata = [
    {"name": "Get"},
    {"name": "Post"},
    {"name": "Update"},
    {"name": "Remove"}
]

app = FastAPI(
    title="To-do List",
    description="Keep track of what you have to do",
    openapi_tags=tags_metadata)

def get_session():
    session = SessionLocal()
    
    try:
        yield session
    finally:
        session.close()

@app.get("/", tags=["Get"])
def root():
    return {"message": "running"}

@app.get("/tasks", response_model=list[TaskResponse], tags=["Get"])
def get_tasks(done: bool | None = None, prioritized: bool | None = None, deadline: bool | None = None, session: Session = Depends(get_session)):
    query = select(Task)
    
    if done != None:
        if done:
            query = query.where(Task.done == True)
        elif not done:
            query = query.where(Task.done == False)

    if prioritized != None:
        if prioritized:
            query = query.where(Task.priority == True)
        elif not prioritized:
            query = query.where(Task.priority == False)

    if deadline != None:
        if deadline:
            query = query.where(Task.deadline.is_not(None))
        elif not deadline:
            query = query.where(Task.deadline.is_(None))
        
    return session.scalars(query).all() 

@app.post("/tasks", response_model=TaskResponse, tags=["Post"])
def create_task(task: TaskCreate, session: Session = Depends(get_session)):
    db_task = Task(**task.model_dump())
    
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    
    return db_task

@app.put("tasks", response_model=TaskResponse, tags=["Update"])
def update_task(task_id: int, task: TaskCreate, session: Session = Depends(get_session)):
    db_task = session.scalar(select(Task).where(Task.id == task_id))
    
    if not db_task:
        raise HTTPException(status_code=404, detail="No task found with this id")
        
    for key, value in task.model_dump().items():
        setattr(db_task, key, value)
        
    session.commit()
    session.refresh(db_task)
    
    return db_task
    
@app.delete("/tasks", tags=["Remove"])
def remove_task(task_id: int, session: Session = Depends(get_session)):
    db_task = session.scalar(select(Task).where(Task.id == task_id))
    
    if not db_task:
        raise HTTPException(status_code=404, detail="No task found with this id")
    
    session.delete(db_task)
    session.commit()
    
    return {"message": "Task successfully deleted."}