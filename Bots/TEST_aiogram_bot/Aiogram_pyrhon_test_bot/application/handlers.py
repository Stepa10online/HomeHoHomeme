import random

import aiogram.types.message
from aiogram import F, Router, Bot, types
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command, CommandObject
from aiogram.enums import ParseMode
from aiogram.exceptions import TelegramBadRequest
from aiogram.utils.media_group import MediaGroupBuilder

import asyncio
from typing import Any, Awaitable, Callable, Dict, List, Union
from aiogram import BaseMiddleware, Bot, Dispatcher, F
from aiogram.types import (
    InputMediaAudio,
    InputMediaDocument,
    InputMediaPhoto,
    InputMediaVideo,
    Message,
    TelegramObject,
)

import application.keyboards as kb

from html import escape
from typing import List, Union

import os

router = Router()

moderation_chat_id = "-1002527249553"
main_chanel_id = "-1002685193856"
ccc_id = "-1002562761627"

message_ids=[]
banned_users={}

user_message:Message = Message
all_group_elements = dict()

# Обязательный класс для работы обрабатывания ботом альбомов
class MediaGroupMiddleware(BaseMiddleware):
    ALBUM_DATA: Dict[str, List[Message]] = {}

    def __init__(self, delay: Union[int, float] = 0):
        self.delay = delay

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: Dict[str, Any],
    ) -> Any:
        if not event.media_group_id:
            return await handler(event, data)

        try:
            self.ALBUM_DATA[event.media_group_id].append(event)
            return  # Don't propagate the event
        except KeyError:
            self.ALBUM_DATA[event.media_group_id] = [event]
            await asyncio.sleep(self.delay)
            data["album"] = self.ALBUM_DATA.pop(event.media_group_id)

        return await handler(event, data)

'''
@router.errors(exception=InvalidQueryID)
async def invalid_query_id_handler(update, error):
    logging.warning('Some text')
    return True
'''

# записывание забаненных пользователей в файл
# TODO:
#   если бот будет лагать, то убрать переписывание пользователей в
#   простое добавление в список и редкую проверку на повторяющихся
#   забаненных пользователей
def rewrite_banlist():
    # "r+" - переписывание файла, убрать данный тег, если будет лагать
    file = open('ban_list.txt', 'r+')
    file.truncate(0)
    for user in banned_users:
        file.write(f"{user} {banned_users[user]}\n")
    file.close()

async def sorry_youv_banned(message: Message):
    if random.randint(0, 1) == 1:
        await message.answer(
            "Сори чатер, но ты забанен, твой ip слили, а на адрес уже было вызван фбр. \n\nХорошего тебе дня!")
    else:
        await message.answer(
            "Сори чатерс, но ты в чёрном списке, твой id в роблокс продан, на адрес уже выехали. \n\nХорошего тебе дня!")

# старт бота
# нужно запустить хотя бы 1 раз, чтобы
# перед началом прочитать список забаненных и
# заполнить нужный массив для корректной
# обработки id пользователей и проверки забаненных
@router.message(CommandStart())
async def cmd_start(message: Message, bot:Bot):
    file = open("ban_list.txt")
    for string in file:
        user_id, username = string.split()
        banned_users[user_id] = username
    file.close()
    await message.answer(
        text="Смелее! Кидай сюда то, что хочешь показать на стриме у Кэт! :з",
        parse_mode=ParseMode.HTML)

# отправить текст для проверки модерацией
async def resend_text_for_checking(message: Message, bot:Bot, anon:bool):
    text = message.text
    if not anon:
        text += f"\n {message.from_user.id} {message.from_user.username}"
    else:
        text += f"\n {message.from_user.id} Anonymous"
    message_ids.append(message.message_id)
    await bot.send_message(
        chat_id=moderation_chat_id,
        text=text,
        reply_markup=kb.moderation_buttons
    )

# отправить фото для проверки модерацией
async def resend_photo_for_checking(message: Message, bot:Bot, anon:bool):
    photo_id = message.photo[-1].file_id
    caption = message.caption
    if message.caption == None:
        caption = ""
    if not anon:
        caption += f"\n {message.from_user.id} {message.from_user.username}"
    else:
        caption += f"\n {message.from_user.id} Anonymous"
    message_ids.append(message.message_id)
    await bot.send_photo(
        chat_id=moderation_chat_id,
        photo=message.photo[-1].file_id,
        caption=caption,
        reply_markup=kb.moderation_buttons,
        has_spoiler=message.has_media_spoiler
    )

# отправить аудио для проверки модерацией
async def resend_audio_for_checking(message: Message, bot:Bot, anon:bool):
    audio = message.audio
    caption = message.caption
    if message.caption == None:
        caption = ""
    if not anon:
        caption += f"\n {message.from_user.id} {message.from_user.username}"
    else:
        caption += f"\n {message.from_user.id} Anonymous"
    message_ids.append(message.message_id)
    await bot.send_audio(
        chat_id=moderation_chat_id,
        audio=audio.file_id,
        caption=caption,
        reply_markup=kb.moderation_buttons
    )

# отправить видео для проверки модерацией
async def resend_video_for_checking(message:Message, bot:Bot, anon:bool):
    video = message.video
    caption = message.caption
    if message.caption == None:
        caption = ""
    if not anon:
        caption += f"\n {message.from_user.id} {message.from_user.username}"
    else:
        caption += f"\n {message.from_user.id} Anonymous"
    message_ids.append(message.message_id)
    await bot.send_video(
        chat_id=moderation_chat_id,
        video=video.file_id,
        caption=caption,
        reply_markup=kb.moderation_buttons,
        has_spoiler=message.has_media_spoiler
    )

# отправить гиф для проверки модерацией
async def resend_animation_for_checking(message:Message, bot:Bot, anon:bool):
    animation = message.animation
    caption = message.caption
    if message.caption == None:
        caption = ""
    if not anon:
        caption += f"\n {message.from_user.id} {message.from_user.username}"
    else:
        caption += f"\n {message.from_user.id} Anonymous"
    message_ids.append(message.message_id)
    await bot.send_animation(
        chat_id = moderation_chat_id,
        animation = animation.file_id,
        caption=caption,
        reply_markup = kb.moderation_buttons,
        has_spoiler=message.has_media_spoiler
    )

# отправить документ(гиф, другие док-ы) для проверки модерацией
async def resend_document_for_checking(message:Message, bot:Bot, anon:bool):
    document = message.document
    caption = message.caption
    if message.caption == None:
        caption = ""
    if not anon:
        caption += f"\n {message.from_user.id} {message.from_user.username}"
    else:
        caption += f"\n {message.from_user.id} Anonymous"
    message_ids.append(message.message_id)
    await bot.send_document(
        chat_id = moderation_chat_id,
        document = document.file_id,
        caption=caption,
        reply_markup = kb.moderation_buttons
    )

# отправить группу для проверки модерацией
async def resend_mediagroup_for_checking(message:Message, bot:Bot, anon:bool):
    message_ids.append(message.message_id)
    id_:int = message.message_id
    caaption:str = ''
    if not anon:
        caption = f"\n {message.from_user.id} {message.from_user.username}"
    else:
        caption = f"\n {message.from_user.id} Anonymous"

    await bot.send_media_group(
        chat_id = moderation_chat_id,
        media=all_group_elements[id_]
    )
    await bot.send_message(
        text=f"Проверка группы {id_} {caption}",
        chat_id=moderation_chat_id,
        reply_markup=kb.moderation_buttons
    )

'''
async def post_(chanel_id:str,call:CallbackQuery,bot: Bot):
    if call.message.text is not None:
        full_text = call.message.text.split(' ')
        str_text = ' '.join(full_text[0:-2])
        text = ''
        if len(call.message.text.split()) != 1:
            if chanel_id == ccc_id:
                text = ''.join(f"{str_text}\n👤<code>{full_text[-1]}</code>")
            else:
                text = call.message.text[:-len(call.message.text.split()[-1])] + \
                          f"<code>{call.message.text.split()[-1]}</code>"
        else:
            text = f"<code>{call.message.text}</code>"
        if chanel_id == ccc_id:
            await bot.send_message(
                chat_id=chanel_id,
                text=text,
                reply_markup=kb.final_buttons
            )
        else:
            await bot.send_message(text=text, chat_id=chanel_id)
        return
    else:
        full_caption = call.message.caption.split(' ')
        str_caption = ' '.join(full_caption[0:-2])
        caption = ''
        if len(call.message.caption.split()) != 1:
            if chanel_id == ccc_id:
                caption = ''.join(f"{str_caption}\n👤<code>{full_caption[-1]}</code>")
            else:
                caption = call.message.caption[:-len(call.message.caption.split()[-1])] + \
                          f"<code>{call.message.caption.split()[-1]}</code>"
        else:
            caption = f"<code>{call.message.caption}</code>"

    if call.message.photo:
        if chanel_id == ccc_id:
            await bot.send_photo(
                chat_id=chanel_id,
                photo=call.message.photo[-1].file_id,
                caption=caption,
                reply_markup=kb.final_buttons,
                has_spoiler=call.message.has_media_spoiler
            )
        else:
            await bot.send_photo(
                chat_id=chanel_id,
                photo=call.message.photo[-1].file_id,
                caption=caption,
                has_spoiler=call.message.has_media_spoiler
            )
        return
    if call.message.audio:
        if chanel_id == ccc_id:
            await bot.send_audio(
                chat_id=chanel_id,
                audio=call.message.audio.file_id,
                caption=caption,
                reply_markup=kb.final_buttons
            )
        else:
            await bot.send_audio(
                chat_id=chanel_id,
                audio=call.message.audio.file_id,
                caption=caption
            )
        return
    if call.message.video:
        if chanel_id == ccc_id:
            await bot.send_video(
                chat_id=chanel_id,
                video=call.message.video.file_id,
                caption=caption,
                reply_markup=kb.final_buttons,
                has_spoiler=call.message.has_media_spoiler
            )
        else:
            await bot.send_video(
                chat_id=chanel_id,
                video=call.message.video.file_id,
                caption=caption,
                has_spoiler=call.message.has_media_spoiler
            )
        return
    if call.message.animation:
        if chanel_id == ccc_id:
            await bot.send_animation(
                chat_id=chanel_id,
                animation=call.message.animation.file_id,
                caption=caption,
                reply_markup=kb.final_buttons,
                has_spoiler=call.message.has_media_spoiler
            )
        else:
            await bot.send_animation(
                chat_id=chanel_id,
                animation=call.message.animation.file_id,
                caption=caption,
                has_spoiler=call.message.has_media_spoiler
            )
        return
    if call.message.document:
        if chanel_id == ccc_id:
            await bot.send_document(
                chat_id=chanel_id,
                document=call.message.document.file_id,
                caption=caption,
                reply_markup=kb.final_buttons
            )
        else:
            await bot.send_document(
                chat_id=chanel_id,
                document=call.message.document.file_id,
                caption=caption
            )
        return
'''

# отправить контент для просмотра
async def send_for_viewing(chanel_id:str, call:CallbackQuery, bot: Bot):

    if len(all_group_elements)>0:
        key = int(call.message.text.split()[-3])
        caption = ''

        full_caption = call.message.text.split(' ')
        str_caption = ' '.join(full_caption[0:-2])

        caption = ''.join(f"\n\n👤<code>{full_caption[-1]}</code>")

        if all_group_elements[key][0].caption is not None:
            all_group_elements[key][0].caption += caption
        else:
            all_group_elements[key][0].caption = caption


        await bot.send_media_group(
            chat_id=chanel_id,
            media=all_group_elements[key]
        )
        all_group_elements.pop(key)
        return

    if call.message.text is not None:
        full_text = call.message.text.split(' ')
        str_text = ' '.join(full_text[0:-2])
        text = ''
        if len(call.message.text.split()) != 1:
            text = ''.join(f"{str_text}\n👤<code>{full_text[-1]}</code>")
        else:
            text = f"<code>{call.message.text}</code>"
        await bot.send_message(
            chat_id=chanel_id,
            text=text,
            reply_markup=kb.final_buttons
        )
        return
    else:
        full_caption = call.message.caption.split(' ')
        str_caption = ' '.join(full_caption[0:-2])
        caption = ''
        if len(call.message.caption.split()) != 1:
            caption = ''.join(f"{str_caption}\n👤<code>{full_caption[-1]}</code>")
        else:
            caption = f"<code>{call.message.caption}</code>"

    if call.message.photo:
        await bot.send_photo(
            chat_id=chanel_id,
            photo=call.message.photo[-1].file_id,
            caption=caption,
            reply_markup=kb.final_buttons,
            has_spoiler=call.message.has_media_spoiler
        )
        return
    if call.message.audio:
        await bot.send_audio(
            chat_id=chanel_id,
            audio=call.message.audio.file_id,
            caption=caption,
            reply_markup=kb.final_buttons
        )
        return
    if call.message.video:
        await bot.send_video(
            chat_id=chanel_id,
            video=call.message.video.file_id,
            caption=caption,
            reply_markup=kb.final_buttons,
            has_spoiler=call.message.has_media_spoiler
        )
        return
    if call.message.animation:
        await bot.send_animation(
            chat_id=chanel_id,
            animation=call.message.animation.file_id,
            caption=caption,
            reply_markup=kb.final_buttons,
            has_spoiler=call.message.has_media_spoiler
        )
        return
    if call.message.document:
        await bot.send_document(
            chat_id=chanel_id,
            document=call.message.document.file_id,
            caption=caption,
            reply_markup=kb.final_buttons
        )
        return

# отправить контент на проверку модераторами
async def send(bot:Bot, anon:bool): # отправить на проверку
    if user_message.media_group_id:
        await resend_mediagroup_for_checking(user_message, bot,anon)
    elif user_message.text:
        await resend_text_for_checking(user_message, bot, anon)
    elif user_message.photo:
        await resend_photo_for_checking(user_message, bot, anon)
    elif user_message.video:
        await resend_video_for_checking(user_message, bot, anon)
    elif user_message.audio:
        await resend_audio_for_checking(user_message, bot, anon)
    elif user_message.document:
        await resend_document_for_checking(user_message, bot, anon)

# подтвердить отправку контента анонимно
@router.callback_query(F.data == 'stay_anon')
async def send_anon(call:CallbackQuery, bot:Bot):
    await send(bot, True)
    # await call.answer('Сообщение отправлено✅')
    await bot.answer_callback_query(callback_query_id=call.id, text='Сообщение отправлено✅')
    await bot.delete_message(chat_id=call.message.chat.id, message_id=call.message.message_id)

#  подтвердить отправку контента с подписью ника
@router.callback_query(F.data == 'not_anon')
async def send_subscribed(call:CallbackQuery, bot:Bot):
    await send(bot, False)
    # await call.answer('Сообщение отправлено✅')
    await bot.answer_callback_query(callback_query_id=call.id, text='Сообщение отправлено✅')
    await bot.delete_message(chat_id=call.message.chat.id, message_id=call.message.message_id)

'''
@router.callback_query(F.data == 'post')
async def post_to_main(call:CallbackQuery,bot: Bot):
    await post(main_chanel_id, call, bot)
    await call.message.edit_reply_markup(reply_markup=kb.clear_button)
    await call.answer('Вы запостити✔️')
'''

# одобрение контента модерами
@router.callback_query(F.data == 'approve')
async def send_to_head(call:CallbackQuery,bot: Bot):
    # await call.answer('Вы одобрили контент✔️')
    await bot.answer_callback_query(callback_query_id=call.id, text='Вы одобрили контент✔️')
    await send_for_viewing(ccc_id, call, bot)
    await call.message.edit_reply_markup(reply_markup=kb.approved)
    # await bot.delete_message(chat_id=call.message.chat.id, message_id=call.message.message_id)

# контент уже был одобрен
@router.callback_query(F.data == 'approved')
async def approved(call:CallbackQuery,bot:Bot):
    # await call.answer('Сообщение уже одобренно')
    await bot.answer_callback_query(callback_query_id=call.id, text='Сообщение уже одобренно')

# разбан пользователя
@router.callback_query(F.data == 'unban')
async def unban_user(call:CallbackQuery, bot:Bot):
    global banned_users

    user_id = ""

    if call.message.caption:
        user_id = call.message.caption.split()[-2]
    else:
        user_id = call.message.text.split()[-2]

    await call.message.edit_reply_markup(reply_markup=kb.moderation_buttons)

    if user_id not in banned_users.keys():
        # await call.answer('Данный человек уже разбанен')
        await bot.answer_callback_query(callback_query_id=call.id, text='Данный человек уже разбанен')
        return

    banned_users.pop(user_id)

    rewrite_banlist()

    # await call.answer('Данный человек был разбанен')
    await bot.answer_callback_query(callback_query_id=call.id, text='Данный человек был разбанен')

# бан пользователя
@router.callback_query(F.data == 'ban')
async def ban_user(call:CallbackQuery, bot:Bot):
    global banned_users

    user_id = ""
    username = ""

    if call.message.caption:
        user_id = call.message.caption.split()[-2]
        username = call.message.caption.split()[-1]
    else:
        user_id = call.message.text.split()[-2]
        username = call.message.text.split()[-1]

    if user_id in banned_users:
        # await call.answer("Данный человек уже забанен")
        await bot.answer_callback_query(callback_query_id=call.id, text='Данный человек был забанен')
        return

    banned_users[user_id] = username

    file = open("ban_list.txt")
    for string in file:
        user_id, username = string.split()
        banned_users[user_id] = username
    file.close()

    rewrite_banlist()

    await call.message.edit_reply_markup(reply_markup=kb.unban_button)

    # await call.answer('Данный человек был забанен')
    await bot.answer_callback_query(callback_query_id=call.id, text='Данный человек был забанен')

# вывод пустого сообщения (для правильной обработки callback_query)
@router.callback_query(F.data == 'blank')
async def blank(call:CallbackQuery, bot:Bot):
    # await call.answer('')
    await bot.answer_callback_query(callback_query_id=call.id, text='')

# вывод "Сообщение нельзя расцензурить"
@router.callback_query(F.data == 'censored')
async def censored(call:CallbackQuery, bot:Bot):
    # await call.answer('Сообщение нельзя расцензурить')
    await bot.answer_callback_query(callback_query_id=call.id, text='Сообщение нельзя расцензурить')

# вывод "сообщение зацензурено"
@router.callback_query(F.data == 'censor')
async def delete_message(call:CallbackQuery, bot:Bot):
    await call.message.edit_reply_markup(reply_markup=kb.censored)
    # await call.answer('Вы зацензурили сообщение')
    await bot.answer_callback_query(callback_query_id=call.id, text='Вы зацензурили сообщение')

# вывод id-шника
@router.message(Command('myid'))
async def get_user_id(message:Message):
    await message.answer(f"Ваш id: <code>{message.from_user.id}</code>")

# алгоритм команды разбана (/unban)
# и произведение разбана
@router.message(Command('unban'))
async def unban_user(message:Message, command:CommandObject):
    if str(message.chat.id) != moderation_chat_id:
        return
    if command.args is None:
        await message.answer(
            "Ошибка: не передан username пользователя"
        )
        return
    try:
        username = command.args.split(" ", maxsplit=1)
    except ValueError:
        await message.answer(
            "Ошибка: неправильный форрмат команды. Пример:\n"
            "/unban (string)<username>"
        )
        return
    print(''.join(username), banned_users.values())
    if ''.join(username) in banned_users.values():
        await message.delete()
        await message.answer(
            "Пользователь разбанен",
            reply_markup=kb.close_buttons
        )
        for user_id in banned_users:
            if banned_users[user_id] == ''.join(username):
                banned_users.pop(user_id)
                break
        rewrite_banlist()
    else:
        await message.answer(
            "Пользователь не найден",
            reply_markup=kb.close_buttons
        )

# удаление конкретного сообщения бота
@router.callback_query(F.data == 'remove_message')
async def remove_message(call:CallbackQuery, bot:Bot):
    await bot.delete_message(chat_id=call.message.chat.id,message_id=call.message.message_id)
    # await call.answer("")
    await bot.answer_callback_query(callback_query_id=call.id, text='')

# очистить все сообщения бота
# в чате "проверенного контента"
@router.callback_query(F.data == 'clear_bh')
async def cmd_clear(call:CallbackQuery, bot: Bot) -> None:
    cnt = call.message.message_id
    while cnt != 0:
        try:
            await bot.delete_message(chat_id=call.message.chat.id, message_id=cnt)
        except TelegramBadRequest as ex:
            pass
        cnt-=1

    # await call.answer("Все сообщения удалены")
    await bot.answer_callback_query(callback_query_id=call.id, text='Все сообщения удалены')

# обработчик альбомов
@router.message(F.media_group_id)
async def handle_albums(message: Message, album: List[Message]):
    '''
        await message.answer("Вы не можете отправлять группу изображений/видео. Если хотите отправить несколько сообщений "
                             "- разбейте группу на несколько сообщений. Для удобства можете пронумеровать сообщения, "
                             "чтобы Кэт могла понять в каком порядке смотреть. Извините за причиненные неудобства :'(")
        return
    '''

    """This handler will receive a complete album of any type."""
    group_elements = []
    for element in album:
        caption = None
        if element.caption is not None:
            caption = element.caption
        caption_kwargs = {
            "caption": caption,
            "caption_entities": element.caption_entities
        }

        if element.photo:
            input_media = InputMediaPhoto(media=element.photo[-1].file_id, **caption_kwargs)
        elif element.video:
            input_media = InputMediaVideo(media=element.video.file_id, **caption_kwargs)
        elif element.document:
            input_media = InputMediaDocument(media=element.document.file_id, **caption_kwargs)
        elif element.audio:
            input_media = InputMediaAudio(media=element.audio.file_id, **caption_kwargs)
        else:
            return message.answer("Один из присланных типов не поддерживается!")

        group_elements.append(input_media)

    await asyncio.sleep(5)


    if str(message.chat.id) == ccc_id or str(message.chat.id) == moderation_chat_id:
        return
    if str(message.from_user.id) in banned_users.keys():
        await sorry_youv_banned(message)
        return

    global user_message, all_group_elements
    user_message = message

    if len(group_elements) > 3:
        await message.answer(text=f"Присылать группу можно максимум из {3} приложений. Отправить первые {3}?",
                             reply_markup=kb.anonymous_choice_for_group)
        group_elements = group_elements[:3]
    else:
        await message.answer(
            text=f"Остаться аноном?",
            reply_markup=kb.anonymous_choice
        )

    all_group_elements[message.message_id] = group_elements
    # group_elements.clear()

# ловить все сообщения, проверять в бане ли человек,
# проверять чтобы присланный контент не был из
# "SC группа модерации" или "SC проверенный контент"
@router.message()
async def message_handler(message:Message):
    if str(message.chat.id) == ccc_id or str(message.chat.id) == moderation_chat_id:
        return
    if str(message.from_user.id) in banned_users.keys():
        await sorry_youv_banned(message)
        return

    global user_message
    user_message = message

    await message.answer(text="Остаться анонимным?", reply_markup=kb.anonymous_choice)
