import asyncio

from aiogram import Bot, Dispatcher
from aiogram.types import Message, FSInputFile

bot = Bot(token='7038251416:AAFfarXOazuDw5GhcN7F0Fuk2VCWCF42GN0')
dp = Dispatcher()
#-1002665507904
@dp.message()
async def message_handler(message: Message):
    # image_file = FSInputFile(path="CheKak.jpg")
    image_id = "AgACAgIAAyEGAASd49eSAAMjaE_SbDNFhB222_rZItGXOXwEzqkAAiP4MRtlhIFKOcPhyAABqbN_AQADAgADeQADNgQ"

    if message.from_user.id == 777000:
        await bot.send_photo(   chat_id=-1002665507904,
                                reply_to_message_id=message.message_id,
                                photo=image_id,
                                caption="Здарова, пёс)0))\n\n"
                                "<a href='https://telegra.ph/Osnovnye-rules-a-i-kommentariev-05-21'>⚠️ Вот Тебе правила ⚠️</a> ←←-- чтоб потом не орал, что жизнь к Тебе несправедлива\n"
                                "<a href='https://t.me/+G82PcZanxeU0YzI0'>А вот тут движ нашего комьюнити происходит 🤙🏻 </a> ←←-- Мы там мемы кидаем, орём, делимся творчеством и устраиваем массовые истерики🔥\n\n"
                                "📎По вопросам сотрудничества писать в ЛС сообщества.",
                                parse_mode='HTML')
# await message.reply_photo(photo=image_id,caption="rules")
    # print(msg_temp.photo[-1].file_id)

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    print('Бот запущен')
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Бот выключен')