from sqlmodel import SQLModel, Field
from typing import Optional, List
from sqlalchemy import Column, JSON

class bt(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    useremail: str = Field(unique=True, index=True)
    tovar: str
       
    class Config:
        json_schema_extra = {  # Исправлено: schema_extra -> json_schema_extra
            "example": {
                "useremail": "customer@example.com",
                "tovar": "stol"
            }
        }
