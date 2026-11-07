"""Main application entry point for the University Smart Helpdesk bot."""
import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.client.telegram import TelegramAPIServer
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage

from app.config import settings
from app.db.database import Database
from app.handlers import (
    admin_handler,
    main_menu_handler,
    faq_handler,
    question_handler,
)

# Import salary routers from RAG directly
import sys
RAG_PATH = str(settings.rag_dir)
if RAG_PATH not in sys.path:
    sys.path.insert(0, RAG_PATH)

try:
    from faculty_salary import router as faculty_salary_router
except Exception:
    faculty_salary_router = None
try:
    from staff_salary import router as staff_salary_router
except Exception:
    staff_salary_router = None

logging.basicConfig(
    level=getattr(logging, settings.log_level, logging.INFO),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler("app.log", encoding="utf-8"),
    ],
)
logger = logging.getLogger("helpdesk-bot")


async def main() -> None:
    """Main application entry point."""
    db = Database(settings.db_path)
    await db.init()
    logger.info("Database initialized at %s", settings.db_path)

    session = AiohttpSession(api=TelegramAPIServer.from_base(settings.bot_api_base))
    bot = Bot(
        token=settings.bot_token,
        session=session,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    logger.info("Using Bot API base: %s", settings.bot_api_base)
    storage = MemoryStorage()
    # Inject db into handler context via workflow_data
    dp = Dispatcher(storage=storage, db=db)

    dp.include_router(main_menu_handler.router)
    dp.include_router(faq_handler.router)
    dp.include_router(question_handler.router)
    if faculty_salary_router:
        dp.include_router(faculty_salary_router)
        logger.info("Included faculty_salary router from RAG")
    if staff_salary_router:
        dp.include_router(staff_salary_router)
        logger.info("Included staff_salary router from RAG")
    dp.include_router(admin_handler.router)

    logger.info("Starting University Smart Helpdesk bot...")
    await dp.start_polling(
        bot,
        allowed_updates=dp.resolve_used_update_types(),
        drop_pending_updates=True,
    )


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
        sys.exit(0)
    except Exception as e:
        logging.exception("Critical error: %s", e)
        sys.exit(1)