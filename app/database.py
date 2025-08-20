from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Correct MySQL connection URL with URL-encoded password
DATABASE_URI = "mysql+pymysql://root:Quartz%40123@127.0.0.1:3306/fall_prevention_db"

# Create the database engine
engine = create_engine(DATABASE_URI, pool_pre_ping=True)

# Create a session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for ORM models
Base = declarative_base()


# Dependency to get the database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
