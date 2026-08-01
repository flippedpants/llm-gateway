from psycopg_pool import ConnectionPool

from core.config import settings

pool = ConnectionPool(
    conninfo=settings.database_url,
    min_size=settings.min_connection_pool_size,
    max_size=settings.max_connection_pool_size
)

def connect_to_database():
    with pool.connection() as conn:
        yield conn

# def create_table():
#     with pool.connection() as conn, conn.cursor() as cur:
#         cur.execute("""
#                 CREATE TABLE IF NOT EXISTS users(
#                     id PRIMARY KEY,
#                     name VARCHAR(50) NOT NULL,
#                     email VARCHAR(255) NOT NULL
#                 )
#                 """)
    
#     print("Users table created!")