from fastapi import FastAPI
from app.schemas import UserCreate, User
from app.crud import create_user, get_users, get_user, delete_user


app = FastAPI(title="User API")


@app.get("/users", response_model=list[User])
def read_users():
    return get_users()


@app.get("/users/{user_id}", response_model=User)
def read_user(user_id: int):
    return get_user(user_id)


@app.post("/users", response_model=User)
def add_user(user: UserCreate):
    return create_user(user)


@app.delete("/users/{user_id}")
def remove_user(user_id: int):
    return delete_user(user_id)