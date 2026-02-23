import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from config import config



async def main():
    bot=Bot(token=config.BOT_TOKEN)
    dp=Dispatcher(storage=MemoryStorage())

    # db= Database()
    # await db.connect()

    await dp.start_polling(bot)

    dp["db"]=db

    await dp.start_polling(bot)

if __name__=="__main__":
    asyncio.run(main())