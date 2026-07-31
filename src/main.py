from fastapi import FastAPI
from pydantic import BaseModel

from src.core.config import create_table

app = FastAPI()
print("Server running on port - 8000")

class User(BaseModel):
    name: str
    age: int | None = None

@app.get("/")
async def check_root():
    return {"message": "server is running"}

def main():
    print("Hello from llm-gateway!")
    create_table()

if __name__ == "__main__":
    main()
