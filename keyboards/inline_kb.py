from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def start_search_inline():
   keyboard = InlineKeyboardMarkup(
     inline_keyboard= [
       [InlineKeyboardButton(text='🔍 Start search', callback_data="start_search")]
     ]
   )
   return keyboard


def get_game_inline(games: list):
  keyboard_builder = []
  for game in games:
        title = game['external']
        price = game['cheapest']

        button_text = f"{title} (${price})"

        button = InlineKeyboardButton(
            text=button_text, 
            callback_data=f"track:{game['gameID']}"
        )
        keyboard_builder.append([button])
        
  return InlineKeyboardMarkup(inline_keyboard=keyboard_builder)


def info_game_inline(store_url: str):
    buy_keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛒 Open Store Page", url=store_url)]
    ])
    return buy_keyboard
