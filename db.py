import os
from typing import Optional, List
from sqlmodel import Field, SQLModel, create_engine, Session
from sqlalchemy import Column
from dotenv import load_dotenv

load_dotenv()

# We default to a local SQLite database for quick local snapshot testing.
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./multiagent.db")

engine = create_engine(DATABASE_URL, echo=False)

class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: str
    status: str = Field(default="pending")

class Event(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    start_time: str
    end_time: str

class Note(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    content: str

def create_db_and_tables():
    try:
        SQLModel.metadata.create_all(engine)
        print("Database synchronized successfully.")
    except Exception as e:
        print(f"Warning: Database creation failed. Error: {e}")

def get_session():
    with Session(engine) as session:
        yield session

# Initialize DB when this file is loaded for the first time
create_db_and_tables()
