# tinyorm/db.py
import psycopg
from contextlib import contextmanager

DATABASE_URL = "postgresql://postgres:newpassword@localhost:5432/tinyorm"

@contextmanager
def get_connection():
    with psycopg.connect(DATABASE_URL) as conn:
        yield conn