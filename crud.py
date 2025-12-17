from app.models import UserModel
from app.schemas import UserCreate


users = []


def create_user(user: UserCreate):
    new_user = UserModel(id=len(users)+1, name=user.name, email=user.email)
    users.append(new_user)
    return new_user


def get_users():
    return users

def get_user(user_id: int):
    for user in users:
        if user.id == user_id:
            return user
        return None


def delete_user(user_id: int):
    global users
    users = [u for u in users if u.id != user_id]
    return {"message": "User deleted"}