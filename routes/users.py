from fastapi import APIRouter, HTTPException, status
from models.user import User, UserSignIn
from database.connection import Database
from beanie.odm.documents import PydanticObjectId

user_router = APIRouter(
    tags=["User"]
)

user_database = Database(User)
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
    user_exist = await User.find_one(User.email == user.email)
    
    if not user_exist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User with email does not exist."
        )
    
    if user_exist.password == user.password:
        return {
            "message": "User signed in successfully."
        }
    
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid details passed."
    )

@user_router.post("/signup")
async def sign_user_up(user: User) -> dict:
    user_exist = await User.find_one(User.email == user.email)
    
    if user_exist:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with email provided exists already."
        )
    
    await user_database.save(user)
    
    return {
        "message": "User created successfully"
    }