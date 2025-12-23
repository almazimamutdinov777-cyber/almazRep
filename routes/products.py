from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from database.connection import get_session
from models.products import Product, ProductUpdate
from typing import List

product_router = APIRouter(tags=["Products"])

@product_router.get("/", response_model=List[Product])
async def retrieve_all_products(session: Session = Depends(get_session)) -> List[Product]:
    statement = select(Product)
    products = session.exec(statement).all()
    return products

@product_router.get("/{id}", response_model=Product)
async def retrieve_product(id: int, session: Session = Depends(get_session)) -> Product:
    product = session.get(Product, id)
    if product:
        return product
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Product with supplied ID does not exist"
    )

@product_router.post("/new")
async def create_product(new_product: Product, session: Session = Depends(get_session)) -> dict:
    session.add(new_product)
    session.commit()
    session.refresh(new_product)
    return {
        "message": "Product created successfully",
        "id": new_product.id
    }

@product_router.put("/edit/{id}", response_model=Product)
async def update_product(id: int, new_data: ProductUpdate, session: Session = Depends(get_session)) -> Product:
    product = session.get(Product, id)
    if product:
        # Преобразуем данные в словарь и обновляем только переданные поля
        product_data = new_data.dict(exclude_unset=True)
        for key, value in product_data.items():
            setattr(product, key, value)
        
        session.add(product)
        session.commit()
        session.refresh(product)
        return product
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Product with supplied ID does not exist"
    )

@product_router.delete("/delete/{id}")
async def delete_product(id: int, session: Session = Depends(get_session)) -> dict:
    product = session.get(Product, id)
    if product:
        session.delete(product)
        session.commit()
        return {
            "message": "Product deleted successfully"
        }
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Product with supplied ID does not exist"
    )