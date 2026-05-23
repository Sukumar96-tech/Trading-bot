"""
Order placement module for the trading bot.
Handles MARKET and LIMIT order placement with validation and response formatting.
"""

from typing import Dict, Any, Tuple
from bot.client import BinanceFuturesClient
from bot.validators import InputValidator
from bot.exceptions import OrderPlacementError, ValidationError, APIRequestError
from bot.logging_config import logger
from bot.utils import (
    retry_on_failure,
    extract_order_details,
    print_order_summary,
    print_order_result,
)
from bot import constants


class OrderManager:
    """
    Manages order placement on Binance Futures.
    Coordinates between validators, client, and response formatting.
    """

    def __init__(self, client: BinanceFuturesClient) -> None:
        """
        Initialize OrderManager with Binance client.

        Args:
            client: BinanceFuturesClient instance
        """
        self.client = client
        self.validator = InputValidator()

    @retry_on_failure(
        max_attempts=constants.MAX_RETRIES,
        delay=constants.RETRY_DELAY,
        backoff_factor=2.0
    )
    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        print_output: bool = True
    ) -> Dict[str, Any]:
        """
        Place a MARKET order with validation and error handling.

        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
            side: Order side ('BUY' or 'SELL')
            quantity: Order quantity
            print_output: Whether to print formatted output

        Returns:
            dict: Order response from API

        Raises:
            ValidationError: If input validation fails
            OrderPlacementError: If order placement fails
        """
        try:
            # Validate inputs
            validated_symbol, validated_side, validated_quantity = (
                self.validator.validate_market_order_inputs(symbol, side, str(quantity))
            )

            if print_output:
                print_order_summary(validated_symbol, validated_side, "MARKET", validated_quantity)

            logger.info(
                f"Placing MARKET order: {validated_side} {validated_quantity} {validated_symbol}"
            )

            # Place order via client
            response = self.client.place_market_order(
                symbol=validated_symbol,
                side=validated_side,
                quantity=validated_quantity
            )

            logger.info(f"Market order response: {response}")

            if print_output:
                print_order_result(response, success=True)

            return response

        except ValidationError as e:
            error_msg = f"Input validation failed: {str(e)}"
            logger.error(error_msg)
            if print_output:
                print_order_result({"error": str(e)}, success=False)
            raise OrderPlacementError(error_msg)
        except APIRequestError as e:
            error_msg = f"API request failed: {str(e)}"
            logger.error(error_msg)
            if print_output:
                print_order_result({"error": str(e)}, success=False)
            raise OrderPlacementError(error_msg)
        except Exception as e:
            error_msg = f"Unexpected error placing market order: {str(e)}"
            logger.error(error_msg)
            if print_output:
                print_order_result({"error": str(e)}, success=False)
            raise OrderPlacementError(error_msg)

    @retry_on_failure(
        max_attempts=constants.MAX_RETRIES,
        delay=constants.RETRY_DELAY,
        backoff_factor=2.0
    )
    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float,
        print_output: bool = True
    ) -> Dict[str, Any]:
        """
        Place a LIMIT order with validation and error handling.

        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
            side: Order side ('BUY' or 'SELL')
            quantity: Order quantity
            price: Limit price
            print_output: Whether to print formatted output

        Returns:
            dict: Order response from API

        Raises:
            ValidationError: If input validation fails
            OrderPlacementError: If order placement fails
        """
        try:
            # Validate inputs
            validated_symbol, validated_side, validated_quantity, validated_price = (
                self.validator.validate_limit_order_inputs(
                    symbol, side, str(quantity), str(price)
                )
            )

            if print_output:
                print_order_summary(
                    validated_symbol,
                    validated_side,
                    "LIMIT",
                    validated_quantity,
                    validated_price
                )

            logger.info(
                f"Placing LIMIT order: {validated_side} {validated_quantity} {validated_symbol} @ {validated_price}"
            )

            # Place order via client
            response = self.client.place_limit_order(
                symbol=validated_symbol,
                side=validated_side,
                quantity=validated_quantity,
                price=validated_price
            )

            logger.info(f"Limit order response: {response}")

            if print_output:
                print_order_result(response, success=True)

            return response

        except ValidationError as e:
            error_msg = f"Input validation failed: {str(e)}"
            logger.error(error_msg)
            if print_output:
                print_order_result({"error": str(e)}, success=False)
            raise OrderPlacementError(error_msg)
        except APIRequestError as e:
            error_msg = f"API request failed: {str(e)}"
            logger.error(error_msg)
            if print_output:
                print_order_result({"error": str(e)}, success=False)
            raise OrderPlacementError(error_msg)
        except Exception as e:
            error_msg = f"Unexpected error placing limit order: {str(e)}"
            logger.error(error_msg)
            if print_output:
                print_order_result({"error": str(e)}, success=False)
            raise OrderPlacementError(error_msg)

    def get_order_status(
        self,
        symbol: str,
        order_id: int,
        print_output: bool = True
    ) -> Dict[str, Any]:
        """
        Get the status of a placed order.

        Args:
            symbol: Trading pair symbol
            order_id: Order ID to query
            print_output: Whether to print formatted output

        Returns:
            dict: Order details

        Raises:
            APIRequestError: If query fails
        """
        try:
            logger.info(f"Querying order status: {symbol} - {order_id}")

            response = self.client.get_order(symbol=symbol, order_id=order_id)

            if print_output:
                print("\n" + "=" * 60)
                print("📊 ORDER STATUS")
                print("=" * 60)
                details = extract_order_details(response)
                for key, value in details.items():
                    print(f"{key:15}: {value}")
                print("=" * 60 + "\n")

            return response

        except Exception as e:
            error_msg = f"Failed to query order status: {str(e)}"
            logger.error(error_msg)
            raise OrderPlacementError(error_msg)

    def cancel_order(
        self,
        symbol: str,
        order_id: int,
        print_output: bool = True
    ) -> Dict[str, Any]:
        """
        Cancel an open order.

        Args:
            symbol: Trading pair symbol
            order_id: Order ID to cancel
            print_output: Whether to print formatted output

        Returns:
            dict: Cancellation response

        Raises:
            APIRequestError: If cancellation fails
        """
        try:
            logger.info(f"Cancelling order: {symbol} - {order_id}")

            response = self.client.cancel_order(symbol=symbol, order_id=order_id)

            if print_output:
                print("\n" + "=" * 60)
                print("🛑 ORDER CANCELLED")
                print("=" * 60)
                details = extract_order_details(response)
                for key, value in details.items():
                    print(f"{key:15}: {value}")
                print("=" * 60 + "\n")

            return response

        except Exception as e:
            error_msg = f"Failed to cancel order: {str(e)}"
            logger.error(error_msg)
            raise OrderPlacementError(error_msg)
