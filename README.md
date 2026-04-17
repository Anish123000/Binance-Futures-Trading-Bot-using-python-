# Binance-Futures-Trading-Bot-using-python-
## Features
- Market & Limit Orders
- BUY / SELL support
- CLI based input
- Logging system
- Error handling

## Setup
pip install -r requirements.txt

## Run Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

## Run Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

## Logs
All logs saved in bot.log
