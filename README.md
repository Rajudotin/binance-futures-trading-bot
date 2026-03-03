# Binance Futures Testnet Trading Bot

## Setup

1. Clone repository
2. Create virtual environment
3. Install dependencies

pip install -r requirements.txt

4. Create .env file:

BINANCE_API_KEY=your_testnet_key
BINANCE_SECRET_KEY=your_testnet_secret

## Run Examples

### Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

## Assumptions

- Only USDT-M futures supported
- Only MARKET and LIMIT orders implemented
- No automatic precision adjustment
- No leverage configuration