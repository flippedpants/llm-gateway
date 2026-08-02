import logging

from db.connection import connect_to_database

logger = logging.getLogger(__name__)

def create_table():
    with connect_to_database() as conn, conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users(
                id INT PRIMARY KEY,
                name VARCHAR(50) NOT NULL,
                email VARCHAR(255)NOT NULL UNIQUE
            )
            """)

        logger.info("Users table created!")

    with connect_to_database() as conn, conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS api_keys(
                id SERIAL PRIMARY KEY,
                user_id INT REFERENCES users(id),
                key_hash TEXT NOT NULL UNIQUE,
                created_at DATE,
                last_used DATE
            )
            """)

        logger.info("api_key table created!")
