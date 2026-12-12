from sqlalchemy import create_engine, URL
from sqlalchemy.orm import sessionmaker
from schemas import Base
import os
from dotenv import load_dotenv

load_dotenv()

url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASS"),
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME")
)

engine = create_engine(url)

SessionLocal = sessionmaker(bind=engine)