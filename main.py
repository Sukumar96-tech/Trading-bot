
#!/usr/bin/env python
"""
Trading Bot - Main Entry Point

A production-grade Python trading bot for Binance Futures Testnet (USDT-M Futures).
Place MARKET and LIMIT orders with full validation, error handling, and logging.

Usage:
    python main.py MARKET --symbol BTCUSDT --side BUY --quantity 0.01
    python main.py LIMIT --symbol BTCUSDT --side SELL --quantity 0.01 --price 50000
    python main.py STATUS --symbol BTCUSDT --order-id 123456789
    python main.py CANCEL --symbol BTCUSDT --order-id 123456789
    python main.py ORDERS --symbol BTCUSDT
"""

import sys
from bot.cli import main
from bot.logging_config import logger


def run() -> int:
    """
    Run the trading bot.

    Returns:
        int: Exit code
    """
    try:
        return main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Bot interrupted by user")
        logger.info("Bot interrupted by user")
        return 130
    except Exception as e:
        print(f"\n❌ Fatal error: {str(e)}")
        logger.critical(f"Fatal error: {str(e)}", exc_info=True)
        return 1


if __name__ == "__main__":
    exit_code = run()
    sys.exit(exit_code)
