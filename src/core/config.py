import os

import psycopg
from dotenv import load_dotenv
from psycopg_pool import ConnectionPool

load_dotenv()
DATABASE_URL = os.environ["DATABAS_URL"]

pool = ConnectionPool(conninfo=DATABASE_URL)

def create_table():
    with pool.connection() as conn, conn.cursor() as cur:
        cur.execute("""
                CREATE TABLE IF NOT EXISTS users(
                    id PRIMARY KEY,
                    name VARCHAR(50) NOT NULL,
                    email VARCHAR(255) NOT NULL
                )
                """)
    
    print("Users table created!")
    