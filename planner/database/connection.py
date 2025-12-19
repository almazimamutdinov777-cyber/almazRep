from beanie import init_beanie, PydanticObjectId
from motor.motor_asyncio import AsyncIOMotorClient
from typing import Optional, Any, List
from pydantic import BaseModel
import os
from models.users import User
from models.events import Event

# Читаем URL из переменной окружения или используем значение по умолчанию
DATABASE_URL = os.getenv("DATABASE_URL", "mongodb://localhost:27017")
DATABASE_NAME = "planner_db"

async def init_mongodb():
    """Инициализация подключения к MongoDB"""
    try:
        client = AsyncIOMotorClient(DATABASE_URL)
        # Проверяем подключение
        await client.admin.command('ping')
        database = client[DATABASE_NAME]
        
        # Инициализируем Beanie
        await init_beanie(
            database=database,
            document_models=[Event, User]
        )
        print("MongoDB initialized successfully")
        return database
    except Exception as e:
        print(f"MongoDB initialization failed: {e}")
        raise

class Database:
    def __init__(self, model):
        self.model = model
    
    async def save(self, document) -> None:
        await document.create()
        return
    
    async def get(self, id: PydanticObjectId) -> Any:
        doc = await self.model.get(id)
        if doc:
            return doc
        return False
    
    async def get_all(self) -> List[Any]:
        docs = await self.model.find_all().to_list()
        return docs
    
    async def update(self, id: PydanticObjectId, body: BaseModel) -> Any:
        doc_id = id
        des_body = body.dict()
        des_body = {k: v for k, v in des_body.items() if v is not None}
        update_query = {
            "$set": {
                field: value for field, value in des_body.items()
            }
        }
        
        doc = await self.get(doc_id)
        if not doc:
            return False
        await doc.update(update_query)
        return doc
    
    async def delete(self, id: PydanticObjectId) -> bool:
        doc = await self.get(id)
        if not doc:
            return False
        await doc.delete()
        return True