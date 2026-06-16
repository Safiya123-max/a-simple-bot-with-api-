from aiogram import Router
import aiohttp


router = Router()


async def search_game_by_title(title: str) -> list:
    url = "https://www.cheapshark.com/api/1.0/games"
    params = {
        "title": title,
        "limit": 5 
    }

    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(url, params=params) as response:
                if response.status == 200:
                    return await response.json()
                return []
            
        except Exception as e:
            print(f"Error: {e}")
            return []    



async def get_game(game_id: int):
    url = f"https://www.cheapshark.com/api/1.0/games"
    params = {"id": game_id}

    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(url, params=params) as response:
                if response.status == 200:
                    data = await response.json()

                    return {
                        "title": data["info"]["title"],
                        "current_price": float(data["deals"][0]["price"]),
                        "retail_price": float(data["deals"][0]["retailPrice"]),
                        "deal_id": data["deals"][0]["dealID"]
                        } 
                return None
            
        except Exception as e:
            print(f"Error {game_id}: {e}")
            return None    
               

async def get_info_game(game_id):
    url = f"https://www.cheapshark.com/api/1.0/games?id={game_id}"
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            if response.status != 200:
                return None
            
            game_data = await response.json()
            best_deal = game_data["deals"][0]

            return {
                "title": game_data["info"]["title"],
                "current_price": best_deal["price"],
                "retail_price": best_deal["retailPrice"],
                "savings": float(best_deal["savings"]),
                "store_url": f"https://www.cheapshark.com/redirect?dealID={best_deal['dealID']}"
            }