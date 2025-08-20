from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# "отправить как анон?"
anonymous_choice = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='👤Да', callback_data='stay_anon'),
     InlineKeyboardButton(text='✌🏻Нет', callback_data='not_anon')]
])

# "отправить группу из 3х сообщений как анон?"
anonymous_choice_for_group = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text=f'👤Да отправь {3} как анон', callback_data='stay_anon'),
     InlineKeyboardButton(text=f'✌🏻Только отправь {3} не анон', callback_data='not_anon')]
])

# moderation
moderation_buttons = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✔️Одобрить', callback_data='approve'),
     InlineKeyboardButton(text='⛔Бан', callback_data='ban'),
     InlineKeyboardButton(text='⚠️Зацензурить', callback_data='censor')],
])

close_buttons = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='❌Удалить сообщение', callback_data='remove_message')]
])

unban_button = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='⛔️Разбанить', callback_data='unban'),
     InlineKeyboardButton(text=' ', callback_data='blank'),
     InlineKeyboardButton(text='⛔️Разбанить', callback_data='unban')]
])

approved = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='✅Одобренно', callback_data='approved')]
])

censored = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='🚫Зацензуренно🚫', callback_data='censored')]
])

# for viewer
final_buttons = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='🗑️Очистить историю', callback_data='clear_bh'),]
])

