from contextlib import contextmanager

from psycopg_pool import ConnectionPool

from core.config import settings

pool = ConnectionPool(
    conninfo=settings.database_url,
    min_size=settings.min_connection_pool_size,
    max_size=settings.max_connection_pool_size
)

@contextmanager
def connect_to_database():
    with pool.connection() as conn:
        yield conn
