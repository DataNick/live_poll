import os
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://poll:poll@localhost:5433/live_poll",
)

engine = create_engine(DATABASE_URL)          # manages the connections to Postgres
SessionLocal = sessionmaker(bind=engine)      # makes a session for each request


class Base(DeclarativeBase):                  # your tables will inherit from this
    pass