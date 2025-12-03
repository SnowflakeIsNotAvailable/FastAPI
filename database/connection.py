from pydantic import BaseModel
from typing import Any, List, Optional, Dict
# Если вы используете MongoDB с Beanie
try:
    from beanie import PydanticObjectId
except ImportError:
    # Если используете другую БД или кастомный ID
    from typing import Union
    PydanticObjectId = Union[str, int]  # Заглушка


class Database:
    def __init__(self, model):
        self.model = model

    async def save(self, document) -> None:
        """Сохранение документа в БД"""
        await document.create()
        return

    async def get(self, id: PydanticObjectId) -> Optional[Any]:
        """Получение документа по ID"""
        try:
            doc = await self.model.get(id)
            return doc
        except Exception:
            return None

    async def get_all(self) -> List[Any]:
        """Получение всех документов"""
        try:
            docs = await self.model.find_all().to_list()
            return docs
        except Exception:
            return []

    async def update(self, id: PydanticObjectId, body: BaseModel) -> Optional[Any]:
        """Обновление документа"""
        try:
            # Получаем документ
            doc = await self.get(id)
            if not doc:
                return None

            # Преобразуем тело запроса в dict и фильтруем None
            update_data = body.dict(exclude_unset=True)
            
            # Обновляем документ
            for field, value in update_data.items():
                setattr(doc, field, value)
            
            # Сохраняем изменения
            await doc.save()
            return doc
        except Exception:
            return None

    async def delete(self, id: PydanticObjectId) -> bool:
        """Удаление документа"""
        try:
            doc = await self.get(id)
            if not doc:
                return False
            
            await doc.delete()
            return True
        except Exception:
            return False

# ДОБАВЬТЕ ЭТО - создание подключения к MongoDB
from motor.motor_asyncio import AsyncIOMotorClient

# Подключение к MongoDB
client = AsyncIOMotorClient("mongodb://localhost:27017")
database = client.planner  # название базы данных

print("Database connection initialized")