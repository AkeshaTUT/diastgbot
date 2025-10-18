import asyncio
import logging
import sys
from pathlib import Path

# Добавляем корневую директорию в PYTHONPATH
root_dir = Path(__file__).parent.parent
sys.path.append(str(root_dir))

from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from src.config import settings
from src.handlers import user, survey

# Enable logging
logging.basicConfig(level=logging.INFO)

# Initialize Bot and Dispatcher
bot = Bot(token=settings.BOT_TOKEN, parse_mode=ParseMode.HTML)
dp = Dispatcher()

# Register routers
dp.include_router(user.router)
dp.include_router(survey.router)

async def main():
    logging.info("Starting bot...")
    
    # Print token for debugging (first 5 and last 5 characters)
    token = settings.BOT_TOKEN
    if token:
        logging.info(f"Token loaded: {token[:5]}...{token[-5:]}")
    else:
        logging.error("BOT_TOKEN is empty!")
        return
    
    # Initialize database
    from src.database.init_db import init_db
    logging.info("Initializing database...")
    await init_db()
    logging.info("Database initialized successfully!")
    
    # Delete webhook before polling
    await bot.delete_webhook(drop_pending_updates=True)
    
    try:
        logging.info("Bot started")
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await bot.session.close()

async def start_bot():
    """Function to start the bot (called from run.py)"""
    await main()

if __name__ == "__main__":
    asyncio.run(main())