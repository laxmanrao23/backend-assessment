from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://localhost/customer_db")

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

for i in range(10):
    try:
        engine = create_engine(DATABASE_URL)
        conn = engine.connect()
        print("Database connected ✅")
        break
    except Exception as e:
        print("DB not ready, retrying...", e)
        time.sleep(3)