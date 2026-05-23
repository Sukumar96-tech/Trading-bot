"""
Configuration management for the trading bot application.
Loads environment variables and provides centralized configuration access.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """
    Configuration class that manages all application settings.
    Loads API credentials from environment variables.
    """

    # API Credentials (loaded from environment)
    BINANCE_API_KEY = os.getenv("BINANCE_API_KEY", "")
    BINANCE_API_SECRET = os.getenv("BINANCE_API_SECRET", "")

    # API URLs
    BINANCE_TESTNET_BASE_URL = "https://testnet.binancefuture.com"
    BINANCE_TESTNET_REST_URL = "https://testnet.binancefuture.com/fapi/v1"

    # API Configuration
    TIMEOUT = 10  # seconds
    MAX_RETRIES = 3
    RETRY_DELAY = 1  # seconds

    # Environment
    ENVIRONMENT = "testnet"

    # Logging
    LOG_LEVEL = "INFO"
    LOG_FILE = "logs/trading.log"

    @classmethod
    def validate_credentials(cls) -> bool:
        """
        Validate that API credentials are configured.

        Returns:
            bool: True if both API key and secret are set, False otherwise.
        """
        return bool(cls.BINANCE_API_KEY and cls.BINANCE_API_SECRET)


# Create a configuration instance
config = Config()
