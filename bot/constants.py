"""
Constants used throughout the trading bot application.
Defines valid order types, sides, retry settings, and API configurations.
"""

# Valid order sides
VALID_SIDES = ["BUY", "SELL"]

# Valid order types
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]

# Retry configuration
MAX_RETRIES = 3
RETRY_DELAY = 1  # seconds

# Timeout settings
API_TIMEOUT = 10  # seconds
CONNECTION_TIMEOUT = 5  # seconds

# API configuration
BINANCE_TESTNET_BASE_URL = "https://testnet.binancefuture.com"
BINANCE_TESTNET_REST_URL = "https://testnet.binancefuture.com/fapi/v1"

# Default values
DEFAULT_SYMBOL_USDT_SUFFIX = "USDT"

# Position modes
POSITION_MODES = ["ISOLATED", "CROSS"]
DEFAULT_POSITION_MODE = "ISOLATED"

# Decimal places for quantity and price validation
MIN_QUANTITY = 0.001
MAX_QUANTITY = 10000

# Log file configuration
LOG_FILE = "logs/trading.log"
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# Success messages
SUCCESS_ORDER_PLACED = "✓ Order placed successfully"
SUCCESS_ORDER_RETRIEVED = "✓ Order retrieved successfully"

# Error messages
ERROR_INVALID_SYMBOL = "Invalid symbol format"
ERROR_INVALID_SIDE = "Invalid side. Must be BUY or SELL"
ERROR_INVALID_ORDER_TYPE = "Invalid order type. Must be MARKET or LIMIT"
ERROR_INVALID_QUANTITY = "Invalid quantity. Must be positive number"
ERROR_INVALID_PRICE = "Invalid price. Must be positive number for LIMIT orders"
ERROR_MISSING_PRICE = "Price is required for LIMIT orders"
ERROR_API_CONNECTION = "Failed to connect to Binance API"
ERROR_INVALID_CREDENTIALS = "Invalid API credentials"
