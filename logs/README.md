# Binance Futures Trading Bot

## Requirements
- Python 3.13
- Binance Futures Testnet Account

## Installation

pip install -r requirements.txt

## Configure

Create a .env file:

BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_secret_key

## Run Market Order

python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

## Run Limit Order

python main.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 100000

## Project Structure

bot/
client.py
orders.py
validators.py
logging_config.py

main.py
README.md
requirements.txt
