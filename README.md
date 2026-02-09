# Crypto Spread Bot 🐹💰

A Telegram bot for calculating inter-exchange spreads and potential profit. Perfect for crypto traders and arbitrage enthusiasts.

The bot is designed in a **crypto-hamster** style: cute, informative, and shows spread percentage and profit based on the position entered.

---

## 📌 Features

- Calculate inter-exchange spread (%)  
- Calculate profit ($) based on position size  
- Auto-pin welcome message in the chat  
- Log all user inputs in the console  

---

## ⚡ Example Usage

**User input:**  
0.19528 0.18360 59407


**Bot response:**  
Spread - 6.36%
Calculated profit - 693.87$


**Command /start:**  
Hello! Send me the price and position in the format:
0.15 0.20 100'000
and I will give you the spread (%) and your profit.

Channel: @LBScalp


---

## 🛠 Technologies

- Python 3.13+
- [aiogram 3.x](https://docs.aiogram.dev/) — asynchronous framework for Telegram Bot API

---

## ⚙️ Installation

1. Clone the repository:
```bash
git clone https://github.com/ylevelu/spread_calculate.git
cd spread_calculate

Add your BotFather token in bot.py:

BOT_TOKEN = "YOUR_BOT_TOKEN"
Run the bot:

python main.py

```
🔧 Logging
All user actions (inputs and /start command) are logged in the console for monitoring.

https://t.me/LBScalp
