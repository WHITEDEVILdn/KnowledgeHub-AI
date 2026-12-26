"""Environment settings and database connection."""
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()
SECRET = os.getenv("JWT_SECRET", "")
if len(SECRET) < 32:
    raise RuntimeError("Set JWT_SECRET (32+ characters) in .env")
engine = create_engine(os.getenv("DATABASE_URL", "sqlite:///knowledgehub.db"))

