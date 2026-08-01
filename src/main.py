from fastapi import FastAPI
from pydantic import BaseModel

from db.connection import connect_to_database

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
    connect_to_database()

if __name__ == "__main__":
    main()
