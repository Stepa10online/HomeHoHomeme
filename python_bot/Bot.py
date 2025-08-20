from typing import Final

import telegram
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from telegram._bot import Bot
from telegram.ext._callbackcontext import CallbackContext

TOKEN: Final = "7501568451:AAFYxgjcIiZ6G7bkr6plLVk-eE9NnsGFXfM"
BOT_USERNAME = "@test_bot_for_ketrin_cyst_bot"

# Commands
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot started")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("This bot is not for helping")

async def custom_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("This is a custom command")

def reply_to_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    # Получаем ID сообщения, на которое нужно ответить
    message_id_to_reply = update.message.reply_to_message.message_id
    # Отправляем ответ на это сообщение
    context.bot.send_message(chat_id=update.effective_chat.id,
                             text='Это ответ на сообщение!',
                             reply_to_message_id=message_id_to_reply)
def handle_response(text: str) -> str:
    processed: str = text.lower()

    if 'hello' in processed:
        return "Ку!"
    if 'ответь' in processed:
        reply_to_message()

# def test(message):
#      bot: Bot = Bot(token=TOKEN)
#      if message.text == 'One':    #Если содержимое == 'One',то
#           bot.reply_to(message, 'Введите текст')   #Bot reply 'Введите текст'
#           @bot.message_handler(content_types=['text'])  #Создаём новую функцию ,реагирующую на любое сообщение
#           def message_input_step(message):
#                global text  #объявляем глобальную переменную
#                text = message.text
#                bot.reply_to(message, f'Ваш текст: {message.text}')
#           bot.register_next_step_handler(message, message_input_step) #добавляем следующий шаг, перенаправляющий пользователя на message_input_step


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message_type: str = update.message.chat.type
    text: str = update.message.text
    response: str = handle_response(text)

    # reply_to_message(update,"1")
    # message_id_to_reply = update.message.reply_to_message.message_id

    # bot: Bot = Bot(token=TOKEN)
    # await bot.send_message(update.message.chat_id,"hello")

    print(update)

    t = update.message.text

    user_id = 629733167
    # await context.bot.send_message(chat_id=user_id,text="Это ответ от бота")

    # await context.bot.send_message(chat_id=-1002369861927,text=t,reply_to_message_id=user_id)

    user_reply_id = update.message.reply_to_message.message_id

    # await context.bot.send_message(chat_id=update.effective_chat.id,text="1")
    # await context.bot.send_message(chat_id=update.effective_chat.id,text="1")

    # print("Bot:",response)
    user_name:str = update.message.from_user.username
    user_text:str = update.message.text
    user_reply_name:str = update.message.reply_to_message.from_user.username

    bot_text = '@'+ user_name + ' ' + user_text + ' @' + user_reply_name
    await update.message.reply_text(text=bot_text,reply_to_message_id=user_reply_id)

async def error(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print(f"ERROR {update} caused error {context.error}")


def send_answer(message):
    bot: Bot = Bot(token=TOKEN)
    command = message.text.split(' ',2)
    user_id = command[1]
    answer_text = command[2]
    bot.send_message(chat_id=user_id, text=answer_text)
def main():
    app = Application.builder().token(TOKEN).build()

    print("Bot started")


    # Commands
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("custom", custom_command))

    # Messages
    app.add_handler(MessageHandler(filters.TEXT, handle_message))

    # Errors
    app.add_error_handler(error)

    # Polls the bot
    print("Polling...")
    app.run_polling(poll_interval=3)


if __name__ == "__main__":
    main()