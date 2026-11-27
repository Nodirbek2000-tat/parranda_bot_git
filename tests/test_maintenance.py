"""MAINTENANCE=1: every message / button press gets the apology, the reply keyboard is removed."""
import unittest
from unittest import mock

import support  # noqa: F401  (fake env first)
from support import make_message

from aiogram import types

import maintenance
import texts


class MaintenanceTests(unittest.IsolatedAsyncioTestCase):
    async def test_any_message_gets_the_apology_and_loses_the_keyboard(self) -> None:
        for text in ("/start", "🚀 Platformani ochish", "salom"):
            message = make_message(text)
            await maintenance.any_message(message)
            args, kwargs = message.answer.await_args
            self.assertEqual(args[0], texts.MAINTENANCE)
            self.assertIn("ming bor uzr", args[0])
            self.assertIsInstance(kwargs["reply_markup"], types.ReplyKeyboardRemove)

    async def test_button_press_gets_an_alert(self) -> None:
        callback = mock.MagicMock(spec=types.CallbackQuery)
        callback.answer = mock.AsyncMock()
        await maintenance.any_callback(callback)
        callback.answer.assert_awaited_once_with(texts.MAINTENANCE_SHORT, show_alert=True)

    def test_register_adds_catch_all_handlers(self) -> None:
        dp = mock.MagicMock()
        maintenance.register(dp)
        dp.register_message_handler.assert_called_once()
        self.assertIs(dp.register_message_handler.call_args.args[0], maintenance.any_message)
        self.assertEqual(dp.register_message_handler.call_args.kwargs["state"], "*")
        dp.register_callback_query_handler.assert_called_once()


if __name__ == "__main__":
    unittest.main()
