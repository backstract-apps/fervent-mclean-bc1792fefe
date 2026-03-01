

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-2f0bc0af963c46bc814a46a4bcdf2777-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzIyNjM4NjIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNhMzI4LTRmMDEtNzg5YS1hMTZmLTlkYzcyMDI3ZmU4ZCJdfSwicnciOnsibnMiOlsiMDE5Y2EzMjgtNGYwMS03ODlhLWExNmYtOWRjNzIwMjdmZThkIl19fSwicmlkIjoiNDRhNzVjOTctYzNlNC00Y2M1LWJlODUtZDgyMWI3YmViNWJhIn0.mYIkvIAaNJUxDJFMhug548PHv6KEDsN7v5ITxRQ-jZJqdSXRRLE68tfjVBqJsHkKdRBucKdSb0-uGNfEREDBBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

