import sys
import asyncio
from pathlib import Path

# Добавляем корневую директорию проекта в PYTHONPATH
BASE_DIR = Path(__file__).resolve().parent
sys.path.append(str(BASE_DIR))

if __name__ == "__main__":
    # Запускаем бота
    from src.main import start_bot
    asyncio.run(start_bot())
    os.system(f"{sys.executable} {str(BASE_DIR / 'src' / 'main.py')}")