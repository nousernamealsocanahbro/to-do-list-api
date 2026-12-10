from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from models import Base

engine = create_engine("sqlite:///./tasks.db")

SessionLocal = sessionmaker(bind=engine)

Base.metadata.create_all(engine)