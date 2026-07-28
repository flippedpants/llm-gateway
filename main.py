from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str
    age: int | None = None

@app.get("/")
async def check_root():
    return {"message": "server is running"}

@app.post("/user")
async def add_name(user: User):
    user_dict = user.model_dump()
    return {"message": "Data saved"}

def main():
    print("Hello from llm-gateway!")

if __name__ == "__main__":
    main()
