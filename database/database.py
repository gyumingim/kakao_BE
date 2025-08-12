from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session, declarative_base

DATABASE_URL = "postgresql+psycopg://<USER>:<PASSWORD>@<HOST>/<DB>"

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    # echo=True,  # SQL 로그 확인용
)

SessionLocal = scoped_session(
    sessionmaker(autocommit=False, autoflush=False, bind=engine)
)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
