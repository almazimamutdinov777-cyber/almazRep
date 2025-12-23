from sqlmodel import SQLModel, Field
from typing import Optional, List
from sqlalchemy import Column, JSON

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    password: str
    orders: List[str] = Field(default=[], sa_column=Column(JSON))
    
    class Config:
        json_schema_extra = {  # Исправлено: schema_extra -> json_schema_extra
            "example": {
                "email": "customer@example.com",
                "password": "securepass123",
                "orders": []
            }
        }

class UserSignIn(SQLModel):
    email: str
    password: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "email": "customer@example.com",
                "password": "securepass123"
            }
        }