from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from database.connection import get_session
from models.users import User, UserSignIn

user_router = APIRouter(tags=["User"])

@user_router.post("/signup")
async def sign_new_user(data: User, session: Session = Depends(get_session)) -> dict:
    # Проверяем, существует ли пользователь с таким email
    statement = select(User).where(User.email == data.email)
    existing_user = session.exec(statement).first()
    
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with supplied email exists"
        )
    
    session.add(data)
    session.commit()
    session.refresh(data)
    
    return {
        "message": "User successfully registered!",
        "id": data.id
    }

@user_router.post("/signin")
async def sign_user_in(user: UserSignIn, session: Session = Depends(get_session)) -> dict:
    statement = select(User).where(User.email == user.email)
    existing_user = session.exec(statement).first()
    
    if not existing_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User does not exist"
        )
    
    if existing_user.password != user.password:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Wrong credentials"
        )
    
    return {
        "message": "User signed in successfully",
        "user_id": existing_user.id,
        "email": existing_user.email
    }

@user_router.get("/")
async def get_all_users(session: Session = Depends(get_session)):
    statement = select(User)
    users = session.exec(statement).all()
    return users