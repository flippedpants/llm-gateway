import logging

from fastapi import Depends, HTTPException, status
from fastapi.security import APIKeyHeader

from db.connection import connect_to_database
from services.key_service import hash_key

logger = logging.getLogger(__name__)

api_key_header = APIKeyHeader(name="X-API-Key")

async def get_user(api_key: str = Depends(api_key_header)):
    api_key_hash = hash_key(api_key)

    with connect_to_database() as conn, conn.cursor() as cur:
        cur.execute("""
            SELECT user_id FROM api_keys
            WHERE key_hash = %s;
            """, (api_key_hash,))      #the comma makes it a tuple, without that the query will fail as pycopg will pass it as sequence without the tuple

        result = cur.fetchone()

    if not result:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key",
        )

    user_id = result[0]  # pyright: ignore[reportOptionalSubscript]

    logger.info("User authenticated!")
    return user_id
