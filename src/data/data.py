from dotenv import load_dotenv
import os

from data.Conn import Conn

load_dotenv()
DATABASE_PATH = os.getenv("DATABASE_PATH", "data/macro.db")

def init_connection():
    print(f"[DATA]: Path to database is chosen as {DATABASE_PATH}")
    conn = Conn(DATABASE_PATH)
    return conn

def fetch_macros(conn):
    return conn.fetch("SELECT * FROM macro")
