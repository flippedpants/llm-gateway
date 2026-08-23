from fastapi import FastAPI
from pydantic import BaseModel

from core.logging import setup_logging
from db.model import create_table
from routers import completion, key, users

setup_logging()

app = FastAPI()
print("Server running on port - 8000")

class User(BaseModel):
    name: str
    age: int | None = None

@app.get("/")
def check_root():
    return {"message": "server is running"}

create_table()

print("Hello from LLM-gateway")

app.include_router(users.router, prefix = "/signup", tags=["Users"])
app.include_router(key.router, prefix = "/new_key", tags =["Keys"])
app.include_router(completion.router, prefix="/v1", tags=["Completion"])