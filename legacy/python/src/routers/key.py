import logging
import uuid
from datetime import UTC, datetime

from fastapi import APIRouter

from db.connection import connect_to_database
from services.key_service import generate_api_key, hash_key

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/{user_id}")
def create_new_key(user_id: str):
    api_key = generate_api_key()
    api_key_hash = hash_key(api_key)

    user_id_uuid = uuid.UUID(user_id)

    utc_now = datetime.now(UTC)
    utc_string = utc_now.isoformat()

    with connect_to_database() as conn, conn.cursor() as cur:
        cur.execute("""
            INSERT INTO api_keys(user_id, key_hash, created_at)
            VALUES(%s, %s, %s)
            """, [user_id_uuid, api_key_hash, utc_string])

    logger.info(f"New api key generated for - {user_id}")

    return {"api_key": f"{api_key}"}