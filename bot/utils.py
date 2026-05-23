"""
Utility functions for the trading bot application.
Provides helper functions for formatting responses, retries, and other common tasks.
"""

import json
import time
from datetime import datetime
from typing import Any, Callable, Dict, Optional
from functools import wraps
from bot.logging_config import logger
from bot import constants


def format_response(data: Dict[str, Any]) -> str:
    """
    Format API response as pretty-printed JSON.

    Args:
        data: API response dictionary

    Returns:
        str: Formatted JSON string with indentation
    """
    return json.dumps(data, indent=2, default=str)


def print_success_message(message: str) -> None:
    """
    Print a success message in green color.

    Args:
        message: Success message to print
    """
    GREEN = "\033[92m"
    RESET = "\033[0m"
    print(f"{GREEN}{message}{RESET}")


def print_error_message(message: str) -> None:
    """
    Print an error message in red color.

    Args:
        message: Error message to print
    """
    RED = "\033[91m"
    RESET = "\033[0m"
    print(f"{RED}{message}{RESET}")


def print_info_message(message: str) -> None:
    """
    Print an info message in blue color.

    Args:
        message: Info message to print
    """
    BLUE = "\033[94m"
    RESET = "\033[0m"
    print(f"{BLUE}{message}{RESET}")


def print_warning_message(message: str) -> None:
    """
    Print a warning message in yellow color.

    Args:
        message: Warning message to print
    """
    YELLOW = "\033[93m"
    RESET = "\033[0m"
    print(f"{YELLOW}{message}{RESET}")


def get_timestamp() -> str:
    """
    Get current timestamp in ISO format.

    Returns:
        str: Formatted timestamp
    """
    return datetime.utcnow().isoformat() + "Z"


def retry_on_failure(
    max_attempts: int = constants.MAX_RETRIES,
    delay: int = constants.RETRY_DELAY,
    backoff_factor: float = 1.0,
) -> Callable:
    """
    Decorator to retry a function on failure with exponential backoff.

    Args:
        max_attempts: Maximum number of retry attempts
        delay: Initial delay between retries in seconds
        backoff_factor: Multiply delay by this factor after each retry

    Returns:
        Callable: Decorated function with retry logic
    """

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            current_delay = delay
            last_exception = None

            for attempt in range(1, max_attempts + 1):
                try:
                    logger.info(f"Attempt {attempt}/{max_attempts} for {func.__name__}")
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    if attempt < max_attempts:
                        logger.warning(
                            f"{func.__name__} failed (attempt {attempt}/{max_attempts}). "
                            f"Retrying in {current_delay}s. Error: {str(e)}"
                        )
                        time.sleep(current_delay)
                        current_delay *= backoff_factor
                    else:
                        logger.error(
                            f"{func.__name__} failed after {max_attempts} attempts. Error: {str(e)}"
                        )

            raise last_exception

        return wrapper

    return decorator


def validate_json_response(response: Dict[str, Any]) -> bool:
    """
    Validate if response is a valid JSON dictionary.

    Args:
        response: Response to validate

    Returns:
        bool: True if response is valid dictionary
    """
    return isinstance(response, dict)


def extract_order_details(response: Dict[str, Any]) -> Dict[str, Any]:
    """
    Extract relevant order details from API response.

    Args:
        response: API response containing order details

    Returns:
        dict: Extracted and formatted order details
    """
    details = {
        "orderId": response.get("orderId"),
        "clientOrderId": response.get("clientOrderId"),
        "symbol": response.get("symbol"),
        "side": response.get("side"),
        "type": response.get("type"),
        "timeInForce": response.get("timeInForce"),
        "quantity": response.get("origQty"),
        "price": response.get("price"),
        "executedQty": response.get("executedQty"),
        "avgPrice": response.get("avgPrice"),
        "status": response.get("status"),
        "updateTime": response.get("updateTime"),
        "createTime": response.get("time"),
    }

    # Remove None values
    return {k: v for k, v in details.items() if v is not None}


def format_price_quantity(price: float, quantity: float) -> tuple[str, str]:
    """
    Format price and quantity with appropriate decimal places.

    Args:
        price: Price value
        quantity: Quantity value

    Returns:
        tuple: Formatted (price_str, quantity_str)
    """
    return f"{price:.8f}", f"{quantity:.8f}"


def safe_float_conversion(value: Any, default: float = 0.0) -> float:
    """
    Safely convert value to float.

    Args:
        value: Value to convert
        default: Default value if conversion fails

    Returns:
        float: Converted value or default
    """
    try:
        return float(value)
    except (ValueError, TypeError):
        logger.warning(f"Failed to convert {value} to float, using default {default}")
        return default


def print_order_summary(
    symbol: str, side: str, order_type: str, quantity: float, price: Optional[float] = None
) -> None:
    """
    Print order request summary before sending to API.

    Args:
        symbol: Trading pair symbol
        side: Order side (BUY/SELL)
        order_type: Order type (MARKET/LIMIT)
        quantity: Order quantity
        price: Optional order price (for LIMIT orders)
    """
    print("\n" + "=" * 60)
    print_info_message("📋 ORDER REQUEST SUMMARY")
    print("=" * 60)
    print(f"Symbol:      {symbol}")
    print(f"Side:        {side}")
    print(f"Order Type:  {order_type}")
    print(f"Quantity:    {quantity}")
    if price:
        print(f"Price:       {price}")
    print("=" * 60 + "\n")


def print_order_result(response: Dict[str, Any], success: bool) -> None:
    """
    Print formatted order response.

    Args:
        response: Order response from API
        success: Whether order was placed successfully
    """
    print("\n" + "=" * 60)
    if success:
        print_success_message("✓ ORDER PLACED SUCCESSFULLY")
    else:
        print_error_message("✗ ORDER PLACEMENT FAILED")
    print("=" * 60)

    details = extract_order_details(response)
    for key, value in details.items():
        print(f"{key:15}: {value}")

    print("=" * 60 + "\n")
