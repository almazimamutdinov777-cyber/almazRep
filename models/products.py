from sqlmodel import SQLModel, Field
from typing import Optional, List
from sqlalchemy import Column, JSON

class Product(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: str
    price: float
    category: str
    stock: int = 0
    images: List[str] = Field(default=[], sa_column=Column(JSON))
    
    class Config:
        json_schema_extra = {  # Исправлено: schema_extra -> json_schema_extra
            "example": {
                "id": 1,
                "name": "Деревянный стол",
                "description": "Стол из натурального дерева",
                "price": 15000.0,
                "category": "столы",
                "stock": 10,
                "images": ["table1.jpg", "table2.jpg"]
            }
        }

class ProductUpdate(SQLModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    category: Optional[str] = None
    stock: Optional[int] = None
    images: Optional[List[str]] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Деревянный стол (обновленный)",
                "description": "Стол из натурального дерева с улучшенной отделкой",
                "price": 17000.0,
                "category": "столы",
                "stock": 15,
                "images": ["table1.jpg", "table2.jpg", "table3.jpg"]
            }
        }