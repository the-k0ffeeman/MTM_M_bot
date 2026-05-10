import logging
import sys
import asyncio
from os import getenv
from dotenv import load_dotenv

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message

# Load environment variables
load_dotenv()
TOKEN = getenv("BOT_TOKEN")
DM_ID = int(getenv("DM_ID"))

user_message_counts = {}

# Bot setup
bot = Bot(
    token=TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)
dp = Dispatcher()

@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.answer("[🌊] Привіт! Це бот Миколаївської Творчої Молоді. Тут ти можеш анонімно ділитися своїми малюнками, віршами, піснями та творчістю загалом!")

@dp.message()
async def echo_handler(message: Message) -> None:
    try:
        await message.send_copy(chat_id=DM_ID)
        confirm = await bot.send_message(chat_id=message.chat.id, text="Надіслано успішно! Очікуйте на публікацію поста.")
        await asyncio.sleep(10)
        await message.bot.delete_message(chat_id=message.chat.id, message_id=confirm.message_id)
    except Exception as e:
        chat_id = message.chat.id
        user_message_counts[chat_id] = user_message_counts.get(chat_id, 0) + 1

        print(f"Error forwarding message: {e}")
        await message.answer("Йой! Щось пішло не так. Спробуйте ще раз.")

        if user_message_counts[chat_id] == 2:
            await message.answer("Виникли проблеми? Напишіть: @K0ffeeman")

async def main() -> None:
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    user_message_counts.clear()
    asyncio.run(main())
