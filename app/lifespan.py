"""App Lifespan events"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlalchemy import text

from app import models  # imported so its tables are registered on Base.metadata
from app.database import engine, create_db_and_tables

@asynccontextmanager
async def lifespan(app: FastAPI):
    # --- startup ---
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        print("DB Connection Successful 👍")
    except Exception as e:
        print(f"Did not connect to DB. REASON: {e}")
        raise  # fail fast: don't start an app that can't reach its database

    # create_db_and_tables()

    yield

    # --- shutdown ---
    engine.dispose()  # close all pooled connections cleanly
