from fastapi import APIRouter, HTTPException, status
from models.user import User, UserSignIn

user_router = APIRouter(
    tags=["User"]
)

users = {}

@user_router.post("/signup")
async def sign_new_user(data: User) -> dict:  # Исправлено NewUser на User
    if data.email in users:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with supplied username exists"  # Исправлен перенос строки
        )
    users[data.email] = data
    return {
        "message": "User successfully registered!"
    }

@user_router.post("/signin")
async def sign_user_in(user: UserSignIn) -> dict:
    if user.email not in users:  # Исправлена логика проверки
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,  # Добавлена запятая
            detail="User does not exist"
        )
    if users[user.email].password != user.password:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,  # Добавлена запятая
            detail="Wrong credentials passed"
        )
    return {
        "message": "User signed in successfully"
    }