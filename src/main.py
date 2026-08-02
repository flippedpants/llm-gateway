from fastapi import FastAPI
from pydantic import BaseModel

from core.logging import setup_logging
from db.model import create_table

setup_logging()

app = FastAPI()
print("Server running on port - 8000")

class User(BaseModel):
    name: str
    age: int | None = None

@app.get("/")
def check_root():
    return {"message": "server is running"}

print("Hello from LLM-gateway")
create_table()
