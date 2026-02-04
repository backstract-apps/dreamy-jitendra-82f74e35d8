

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-0bf940736a8e4d3c8dc43af1aa8932c4-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzAxOTI5NzEsInAiOnsicm9hIjp7Im5zIjpbIjEyM2VkNDZlLWNhZTktNDVhNi1hNTExLTVlZjZlNmU4NWZlMCJdfSwicnciOnsibnMiOlsiMTIzZWQ0NmUtY2FlOS00NWE2LWE1MTEtNWVmNmU2ZTg1ZmUwIl19fSwicmlkIjoiZGZkMDljNGEtM2NiMy00N2Y4LTlkOTQtN2MxMzYxYjkwNTVmIn0._KaCLT6FvQbc68UcWmEiAmm7YR_-UMvLaVQujZW0PYVtCXtVhbFHkF5O9XAbmJ-ItvG9Aj3w99mPwE3yIC1fDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

