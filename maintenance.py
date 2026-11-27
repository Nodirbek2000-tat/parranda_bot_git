"""Planned maintenance (MAINTENANCE=1 in .env): the platform is down, the bot only apologises.

Every private message and every button press gets the apology; the reply keyboard and the Web App menu
button are removed so nobody opens the site while it is off. app.py registers these handlers INSTEAD of
the normal ones and does not start the notifier (the backend is down).
"""
from __future__ import annotations

from aiogram import Dispatcher, types

import texts

PRIVATE = types.ChatType.PRIVATE


async def any_message(message: types.Message) -> None:
    await message.answer(texts.MAINTENANCE, reply_markup=types.ReplyKeyboardRemove())


async def any_callback(callback: types.CallbackQuery) -> None:
    await callback.answer(texts.MAINTENANCE_SHORT, show_alert=True)


def register(dp: Dispatcher) -> None:
    dp.register_message_handler(any_message, state="*", content_types=types.ContentType.ANY, chat_type=PRIVATE)
    dp.register_callback_query_handler(any_callback, state="*")
