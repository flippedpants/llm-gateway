import os

import psycopg
from dotenv import load_dotenv
from fastapi import FastAPI
from psycopg_pool import ConnectionPool
from pydantic import BaseModel

load_dotenv()
DATABASE_URL = os.environ["DATABASE_URL"]
pool = ConnectionPool(conninfo=DATABASE_URL, min_size=2, max_size=10)

print("Connected to database!")
with pool.connection() as conn:  # noqa: SIM117
    with conn.cursor() as cur:

        cur.execute(
            """CREATE TABLE IF NOT EXISTS users(
                id SERIAL PRIMARY KEY,
                name VARCHAR(50) NOT NULL,
                age INTEGER
            );"""
        )

print("Table created")

# with conn.cursor() as cur:
#     cur.execute("SELECT current_user, current_database();")
#     print(cur.fetchone())

#     cur.execute("""
#         SELECT has_schema_privilege(current_user, 'public', 'CREATE');
#     """)
#     print(cur.fetchone())

app = FastAPI()
print("Server running on port - 8000")

class User(BaseModel):
    name: str
    age: int | None = None

@app.get("/")
async def check_root():
    return {"message": "server is running"}

@app.post("/user")
async def add_name(user: User):
    with pool.connection() as conn:  # noqa: SIM117
        with conn.cursor() as cur:
            cur.execute(
                """INSERT INTO users(name, age) VALUES(%s, %s);
                """,
                (user.name, user.age)
            )

    return {"message": "User added successfully"}

def main():
    print("Hello from llm-gateway!")

if __name__ == "__main__":
    main()
