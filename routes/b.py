from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from database.connection import get_session
from models.b import bt
from models.users import User
from models.products import Product
from typing import List

b_router = APIRouter(tags=["bt"])

@b_router.get("/")
async def retrieve_all_b(session: Session = Depends(get_session)) -> List[bt]:
    statement = select(bt)
    b = session.exec(statement).all()
    return b

@b_router.post("/new")
async def create_b(new_b: bt, session: Session = Depends(get_session)) -> dict:
    user_stmt = select(User).where(User.email == new_b.useremail)
    user = session.exec(user_stmt).first()
    p_stmt = select(Product).where(Product.name == new_b.tovar)
    product = session.exec(p_stmt).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Пользователь с email '{new_b.useremail}' не найден"
        )
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"продукт '{new_b.tovar}' не найден"
        )

    
    session.add(new_b)
    session.commit()
    session.refresh(new_b)
    
    return {
        "message": "b created successfully",
        "id": new_b.id,
        "user_email": new_b.useremail
    }

@b_router.delete("/{b_id}", status_code=status.HTTP_200_OK)
async def delete_b_by_id(b_id: int, session: Session = Depends(get_session)) -> dict:
    statement = select(bt).where(bt.id == b_id)
    b_record = session.exec(statement).first()
    
    if not b_record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Запись с ID {b_id} не найдена"
        )
    session.delete(b_record)
    session.commit()
    
    return {
        "message": "Запись успешно удалена",
    }