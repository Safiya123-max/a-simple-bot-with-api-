from aiogram import Router, F
from aiogram.utils.chat_action import ChatActionSender
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext
from fsm.states import NameGame
from api import cheapshark_api as ch
from keyboards import inline_kb as kb

router = Router()


@router.callback_query(lambda c: c.data == "start_search")
async def search_start(callback: CallbackQuery, state: FSMContext):
  await callback.message.delete()
  await state.set_state(NameGame.title)
  
  await callback.message.answer(
    "🕹️ <b>Enter the name of the game:</b>",
    parse_mode='HTML')
  await callback.answer()
    


@router.message(NameGame.title, F.text)
async def proccess_game_title(message: Message, state: FSMContext):
  game_name = message.text.strip()
  games = await ch.search_game_by_title(game_name)

  async with ChatActionSender.typing(bot=message.bot, chat_id=message.chat.id):
      games = await ch.search_game_by_title(game_name)

  if not games:
        await message.answer("❌ No games found with that name. Try another one!")
        return

  await state.clear() 
  await message.answer(
      "🔍 <b>Here is what I found. Select a game to track:</b>", 
      parse_mode='HTML',
      reply_markup=kb.get_game_inline(games)
      ) 


@router.callback_query(F.data.startswith("track:"))
async def process_game_details(callback: CallbackQuery):
    game_id = callback.data.split(":")[1]
    game_info = await ch.get_info_game(game_id)

    if not game_info:
        await callback.message.answer("❌ Error fetching game details.")
        return

    details_text = (
        f"🎯 <b>{game_info['title']}</b>\n\n"
        f"💰 <b>Current Price:</b> ${game_info['current_price']}\n"
        f"💵 <b>Regular Price:</b> ${game_info['retail_price']}\n"
        f"🔥 <b>Discount:</b> {game_info['savings']:.0f}%\n"
    )

    await callback.message.answer(
        details_text, reply_markup=kb.info_game_inline(game_info["store_url"]),
        parse_mode="HTML")
    await callback.answer()

