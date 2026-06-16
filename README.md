# 🎮 Telegram Bot for Game Discounts (CheapShark API)

An asynchronous Python Telegram bot that helps users search for current PC game discounts by title and tracks the best deals using the CheapShark API.

## 🚀 Key Features

* **Dynamic Game Search:** Fetches real-time game data via API and instantly displays the top 5 matches using dynamic inline keyboards.
* **Detailed Deal Cards:** Displays current vs. retail prices, calculated savings percentage, and generates direct redirect links to the store pages.
* **Optimized UI/UX:** Implements `ChatActionSender.typing` ("bot is typing...") during API requests for a smooth user experience without spamming temporary messages.
* **Robust State Management (FSM):** Strict input control with automatic reset protection so the bot never freezes on invalid or empty search results.
* **Clean Architecture:** Production-ready project structure where API logic, inline handlers, keyboards, and text templates are strictly decoupled into independent packages using `__init__.py`.

## 🛠 Tech Stack

* **Language:** Python 3.11+
* **Framework:** Aiogram 3.x (Async)
* **HTTP Client:** Aiohttp (for async API requests)
* **API:** CheapShark REST API
* **State Management:** Built-in FSMContext
* **Environment Control:** Python-dotenv

## 💻 Installation & Setup

1. Clone the repository:
```bash
git clone https://github.com/your-username/game-discount-bot.git
cd game-discount-bot

```


2. Create and activate a virtual environment:
```bash
python -m venv venv
.\venv\Scripts\Activate  # On Windows
source venv/bin/activate  # On macOS/Linux

```


3. Install dependencies:
```bash
pip install -r requirements.txt

```


4. Configure environment variables:
Create a `.env` file in the root directory and add your credentials:
```env
BOT_TOKEN=your_telegram_bot_token_here

```


5. Run the bot:
```bash
python main.py

```