from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from keyboards.inline_kb import start_search_inline

router = Router()


@router.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "🎮 <b>Hello! I am a PC game discount tracker</b>\n"
        "Send me the name of a game, and I will notify you "
        "as soon as its price drops",
        parse_mode = 'HTML',
        reply_markup=start_search_inline()
    )