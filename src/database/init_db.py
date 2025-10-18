import asyncio
import sys
from pathlib import Path

# Добавляем корневую директорию в PYTHONPATH
root_dir = Path(__file__).parent.parent.parent
sys.path.append(str(root_dir))

from sqlalchemy.ext.asyncio import create_async_engine
from src.database.database import engine
from src.database.models import Base
from src.config import settings

async def init_db():
    """Initialize database tables"""
    async with engine.begin() as conn:
        # Удаляем все существующие таблицы (только для разработки)
        # await conn.run_sync(Base.metadata.drop_all)
        
        # Создаем таблицы
        await conn.run_sync(Base.metadata.create_all)
    
    try:
        # Создаем все таблицы
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)
            await conn.run_sync(Base.metadata.create_all)
            
        print("База данных успешно инициализирована!")
        
    except Exception as e:
        print(f"Ошибка при инициализации базы данных: {e}")
        return False
    finally:
        await engine.dispose()

    return True

if __name__ == "__main__":
    asyncio.run(init_db())