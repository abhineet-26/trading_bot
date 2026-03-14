# Binance Futures Testnet Trading Bot

A simplified Python CLI application to place orders on the Binance Futures Testnet (USDT-M).

## Features
- Place **MARKET**, **LIMIT**, and **STOP_MARKET** (Bonus) orders.
- Supports **BUY** and **SELL** sides.
- Enhanced CLI UX with prompts, validation, and formatted output using `Typer` and `Rich`.
- Structured code separating API client, order logic, validation, and CLI.
- Comprehensive logging of API requests, responses, and errors.

## Setup

1. **Clone or Extract the repository**
2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure API Credentials**
   Copy `.env.example` to `.env` and add your Binance Futures Testnet API Key and Secret.
   ```bash
   cp .env.example .env
   ```
   Edit `.env`:
   ```env
   BINANCE_API_KEY=your_testnet_api_key
   BINANCE_API_SECRET=your_testnet_api_secret
   ```

## How to Run

You can run the CLI tool using Python. If you don't provide arguments, it will prompt you interactively.

### Interactive Mode
```bash
python cli.py
```

### Command-Line Arguments Mode

**Place a MARKET order:**
```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.01
```

**Place a LIMIT order:**
```bash
python cli.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.01 --price 65000
```

**Place a STOP_MARKET order (Bonus):**
```bash
python cli.py --symbol BTCUSDT --side SELL --order-type STOP_MARKET --quantity 0.01 --stop-price 60000
```

## Assumptions
- The application uses the Binance Futures Testnet (`https://testnet.binancefuture.com`).
- The user has sufficient testnet funds (USDT) to place the orders.
- `GTC` (Good Till Cancel) is used as the default Time In Force for LIMIT orders.
- The `python-dotenv` package is used to load environment variables from the `.env` file.

## Logs
Logs are automatically generated in the `logs/` directory. They include detailed API requests, responses, and any errors encountered during execution.
