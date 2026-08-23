import logging

from db.connection import connect_to_database

logger = logging.getLogger(__name__)

def create_table():
    with connect_to_database() as conn, conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users(
                id UUID PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT UNIQUE,
                password TEXT NOT NULL
            )
            """)

        logger.info("Users table created!")

    with connect_to_database() as conn, conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS api_keys(
                id SERIAL PRIMARY KEY,
                user_id UUID REFERENCES users(id),
                key_hash TEXT NOT NULL UNIQUE,
                created_at TIMESTAMPTZ
            )
            """)

        logger.info("api_key table created!")
