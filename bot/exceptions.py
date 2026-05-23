"""
Custom exceptions for the trading bot application.
Provides specific exception types for different error scenarios.
"""


class TradingBotException(Exception):
    """Base exception class for all trading bot exceptions."""
    pass


class ValidationError(TradingBotException):
    """Raised when input validation fails."""
    pass


class BinanceConnectionError(TradingBotException):
    """Raised when connection to Binance API fails."""
    pass


class OrderPlacementError(TradingBotException):
    """Raised when order placement fails."""
    pass


class APIRequestError(TradingBotException):
    """Raised when API request fails."""
    pass


class InvalidCredentialsError(TradingBotException):
    """Raised when API credentials are invalid."""
    pass


class NetworkError(TradingBotException):
    """Raised when network communication fails."""
    pass
