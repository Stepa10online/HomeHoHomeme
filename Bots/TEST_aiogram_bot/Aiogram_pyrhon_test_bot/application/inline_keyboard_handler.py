from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from aiogram.utils.keyboard import InlineKeyboardBuilder


def ease_link_kb():
    inline_kb_list = [
        [InlineKeyboardButton(text="Пост")],
        [InlineKeyboardButton(text="Бан")],
        [InlineKeyboardButton(text="В мусор")]
    ]



    return InlineKeyboardMarkup(inline_keyboard=inline_kb_list)
