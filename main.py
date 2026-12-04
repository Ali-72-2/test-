from handlers import commands, echo, fsm_add_products
import asyncio
import logging
from config import dp, bot 
from database import db

async def on_startup():
    await db.init_db()
    await bot.send_message (chat_id=6913908235, text="Бот запущен ! ")
    
dp.include_router(router=commands.router_commands)
dp.include_router(router=fsm_add_products.router_fsm)

#echo 
dp.include_router(router=echo.router_echo)

dp.startup.register(on_startup)
if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))