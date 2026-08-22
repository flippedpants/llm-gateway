import logging
import uuid

from fastapi import APIRouter

from db.connection import connect_to_database
from schemas import NewUserRequest
from services.hash_service import hashPassword

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/")
async def create_user(req: NewUserRequest):
    req_dict = req.model_dump()

    user_id= uuid.uuid4()
    password_hash = hashPassword(req_dict["password"])

    with connect_to_database() as conn, conn.cursor() as cur:
        cur.execute("""
            INSERT INTO users(id, name,email,password)
            VALUES(%s, %s, %s, %s)
            """, [user_id, req_dict["name"], req_dict.get("email"), password_hash])

    logger.info("New user created succesfully")

    return {"Message": "Created User successfully", "user_id": f"{user_id}"}
