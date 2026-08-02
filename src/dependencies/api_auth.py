from fastapi import Depends, HTTPException, status
from fastapi.security import APIKeyHeader

from src.db.connection import connect_to_database
from src.services.keyService import hash_key

api_key_header = APIKeyHeader(name="X-API-Key")

async def get_user(api_key: str = Depends(api_key_header)):
    api_key_hash = hash_key(api_key)

    with connect_to_database() as conn, conn.cursor() as cur:
        cur.execute("""
            SELECT user_id FROM api_keys
            WHERE key_hash = %s;
            """, (api_key_hash,))      #the comma makes it a tuple, without that the query will fail as pycopg will pass it as sequence without the tuple

        result = cur.fetchone()

    user_id = result[0]  # pyright: ignore[reportOptionalSubscript]

    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key",
        )
    
    return user_id
