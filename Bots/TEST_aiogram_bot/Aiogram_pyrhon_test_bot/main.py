import asyncio
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from application.handlers import router, MediaGroupMiddleware

# CHAT_ID = '629733167'
MAIN_TEST_BOT_TOKEN = '7501568451:AAFYxgjcIiZ6G7bkr6plLVk-eE9NnsGFXfM'
TOKEN2 = '7746341965:AAGhUI_Z5hO2HrqJ__D5zYf5N4J_68FjYKU'
RULESCAPE_TOKEN = '7589774727:AAH6UoQfI-iLN2xSCZho3GIwZwAP5qs1uuw'
STREAMCHECK_TOKEN = "7151625711:AAH94vqmOzSCEWK6l7c4j4sO-7Jhv6JlFUg"
TOKEN_StreamCheck_bot = "7621021086:AAFUy3tPe00hOtciVS_N1z81C58vtNPoVbk"

async def main() -> None:
    bot = Bot(token=TOKEN_StreamCheck_bot, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()

    dp.include_router(router)

    await bot.delete_webhook(drop_pending_updates=True)
    dp.message.middleware(MediaGroupMiddleware())
    await dp.start_polling(bot)

if __name__ == '__main__':
    print("Бот включен")
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот выключен")
