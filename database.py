

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-a396f1dcb5cf48229599fc848c967dfd-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODAyMDY3MzYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWU3Yzk3LTA5MDEtN2VmZi1hZTMxLWUwMzcxYzBjNjgzOCJdfSwicnciOnsibnMiOlsiMDE5ZTdjOTctMDkwMS03ZWZmLWFlMzEtZTAzNzFjMGM2ODM4Il19fSwicmlkIjoiMTE5MzNlMmItNWY0Zi00Yjg1LTg3ZDQtMTU0NzcwYTI1M2UxIn0.rMOBL4s4e87dBh3kj3sVLYpKnIWSJwIYBHxaY45oo6WdA8_W66-GcadTRsGVqJExccJoLt-tJhxY_am8T24zDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

