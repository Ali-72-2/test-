from handlers import commands 
import asyncio
import logging
from config import dp, bot 

dp.include_router(router=commands.router_commands)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))