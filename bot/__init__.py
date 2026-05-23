"""
Trading Bot Package

A production-grade Python trading bot for Binance Futures Testnet.
Provides modular, secure, and easy-to-use CLI interface for placing orders.
"""

from bot.client import BinanceFuturesClient
from bot.orders import OrderManager
from bot.validators import InputValidator
from bot.cli import TradingBotCLI
from bot.exceptions import (
    TradingBotException,
    ValidationError,
    BinanceConnectionError,
    OrderPlacementError,
    APIRequestError,
)

__version__ = "1.0.0"
__author__ = "Trading Bot Team"

__all__ = [
    "BinanceFuturesClient",
    "OrderManager",
    "InputValidator",
    "TradingBotCLI",
    "TradingBotException",
    "ValidationError",
    "BinanceConnectionError",
    "OrderPlacementError",
    "APIRequestError",
]
