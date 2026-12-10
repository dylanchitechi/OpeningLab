import os
from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import sessionmaker

#Allow python to access .env variables at runtime
load_dotenv()

#Create the database url
DB_URL = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USERNAME")
    database=os.getenv("DB_NAME")
    password=os.getenv("DB_PASSWORD")
    host=os.getenv("DB_HOST")
    port=os.getenv("DB_PORT")
)

#Create the database engine
engine = create_engine(DB_URL, pool_pre_ping=True)

#Base class for orm modules
class Base(DeclarativeBase):
    pass

#Create the database session factory
SessionLocal = sessionmaker(bind=engine)

#Returns a newly created database session when called
def get_db():
    db = SessionLocal()

    try: 
        yield db

    finally:
        db.close()
