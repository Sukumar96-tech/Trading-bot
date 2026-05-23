"""
Binance Futures API client wrapper for the trading bot.
Provides secure connection to Binance Futures Testnet with error handling and retry logic.
"""

import time
from typing import Dict, Any, Optional
from binance.um_futures import UMFutures
from binance.error import ClientError, ServerError
from bot.config import config
from bot.logging_config import logger
from bot.exceptions import (
    BinanceConnectionError,
    InvalidCredentialsError,
    APIRequestError,
    NetworkError,
)
from bot import constants


class BinanceFuturesClient:
    """
    Wrapper for Binance Futures (USDT-M) Testnet API client.
    Handles connection, authentication, and API requests with retry logic.
    """

    def __init__(self) -> None:
        """Initialize Binance Futures Testnet client with credentials."""
        self.client: Optional[UMFutures] = None
        self.api_key = config.BINANCE_API_KEY
        self.api_secret = config.BINANCE_API_SECRET
        self.testnet_mode = True
        self.connected = False

    def connect(self) -> bool:
        """
        Connect to Binance Futures Testnet.

        Validates credentials and establishes connection.

        Returns:
            bool: True if connection successful

        Raises:
            InvalidCredentialsError: If API credentials are missing or invalid
            BinanceConnectionError: If connection fails
        """
        # Validate credentials
        if not self.api_key or not self.api_secret:
            logger.error("Missing API credentials in environment variables")
            raise InvalidCredentialsError(
                "BINANCE_API_KEY and BINANCE_API_SECRET are required. "
                "Please set them in your .env file."
            )

        try:
            # Create UMFutures client in testnet mode
            self.client = UMFutures(
                key=self.api_key,
                secret=self.api_secret,
                base_url=constants.BINANCE_TESTNET_BASE_URL,
            )

            # Test connection by fetching server time
            server_time = self.client.time()
            logger.info(f"Connected to Binance Futures Testnet. Server time: {server_time}")

            self.connected = True
            return True

        except (ClientError, ServerError) as e:
            logger.error(f"Binance API error during connection: {str(e)}")
            raise BinanceConnectionError(f"Failed to connect to Binance: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected error during connection: {str(e)}")
            raise BinanceConnectionError(f"Unexpected error connecting to Binance: {str(e)}")

    def is_connected(self) -> bool:
        """
        Check if client is connected to API.

        Returns:
            bool: True if connected, False otherwise
        """
        return self.connected and self.client is not None

    def get_account_info(self) -> Dict[str, Any]:
        """
        Fetch account information.

        Returns:
            dict: Account information from API

        Raises:
            APIRequestError: If request fails
        """
        if not self.is_connected():
            raise BinanceConnectionError("Not connected to Binance API")

        try:
            account_info = self.client.account()
            logger.info("Account info fetched successfully")
            return account_info
        except (ClientError, ServerError) as e:
            logger.error(f"API error fetching account info: {str(e)}")
            raise APIRequestError(f"Failed to fetch account info: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected error fetching account info: {str(e)}")
            raise APIRequestError(f"Unexpected error fetching account info: {str(e)}")

    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        **kwargs: Any
    ) -> Dict[str, Any]:
        """
        Place a MARKET order on Binance Futures.

        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
            side: Order side ('BUY' or 'SELL')
            quantity: Order quantity
            **kwargs: Additional optional parameters

        Returns:
            dict: Order response from API

        Raises:
            APIRequestError: If order placement fails
            BinanceConnectionError: If not connected
        """
        if not self.is_connected():
            raise BinanceConnectionError("Not connected to Binance API")

        try:
            logger.info(f"Placing MARKET order: {side} {quantity} {symbol}")

            order = self.client.new_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity,
                **kwargs
            )

            logger.info(f"Market order placed successfully: {order.get('orderId')}")
            return order

        except ClientError as e:
            error_msg = f"Client error placing market order: {str(e)}"
            logger.error(error_msg)
            raise APIRequestError(error_msg)
        except ServerError as e:
            error_msg = f"Server error placing market order: {str(e)}"
            logger.error(error_msg)
            raise APIRequestError(error_msg)
        except Exception as e:
            error_msg = f"Unexpected error placing market order: {str(e)}"
            logger.error(error_msg)
            raise APIRequestError(error_msg)

    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float,
        **kwargs: Any
    ) -> Dict[str, Any]:
        """
        Place a LIMIT order on Binance Futures.

        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
            side: Order side ('BUY' or 'SELL')
            quantity: Order quantity
            price: Limit price
            **kwargs: Additional optional parameters

        Returns:
            dict: Order response from API

        Raises:
            APIRequestError: If order placement fails
            BinanceConnectionError: If not connected
        """
        if not self.is_connected():
            raise BinanceConnectionError("Not connected to Binance API")

        try:
            logger.info(f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}")

            order = self.client.new_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce="GTC",  # Good Till Cancelled
                quantity=quantity,
                price=price,
                **kwargs
            )

            logger.info(f"Limit order placed successfully: {order.get('orderId')}")
            return order

        except ClientError as e:
            error_msg = f"Client error placing limit order: {str(e)}"
            logger.error(error_msg)
            raise APIRequestError(error_msg)
        except ServerError as e:
            error_msg = f"Server error placing limit order: {str(e)}"
            logger.error(error_msg)
            raise APIRequestError(error_msg)
        except Exception as e:
            error_msg = f"Unexpected error placing limit order: {str(e)}"
            logger.error(error_msg)
            raise APIRequestError(error_msg)

    def get_order(self, symbol: str, order_id: int) -> Dict[str, Any]:
        """
        Get order status by order ID.

        Args:
            symbol: Trading pair symbol
            order_id: Order ID

        Returns:
            dict: Order details

        Raises:
            APIRequestError: If request fails
        """
        if not self.is_connected():
            raise BinanceConnectionError("Not connected to Binance API")

        try:
            order = self.client.query_order(symbol=symbol, orderId=order_id)
            logger.info(f"Order retrieved: {order_id}")
            return order
        except ClientError as e:
            logger.error(f"Client error retrieving order: {str(e)}")
            raise APIRequestError(f"Failed to retrieve order: {str(e)}")
        except ServerError as e:
            logger.error(f"Server error retrieving order: {str(e)}")
            raise APIRequestError(f"Failed to retrieve order: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected error retrieving order: {str(e)}")
            raise APIRequestError(f"Unexpected error retrieving order: {str(e)}")

    def get_open_orders(self, symbol: Optional[str] = None) -> list:
        """
        Get all open orders.

        Args:
            symbol: Optional symbol to filter orders

        Returns:
            list: List of open orders

        Raises:
            APIRequestError: If request fails
        """
        if not self.is_connected():
            raise BinanceConnectionError("Not connected to Binance API")

        try:
            if symbol:
                orders = self.client.get_open_orders(symbol=symbol)
                logger.info(f"Retrieved {len(orders)} open orders for {symbol}")
            else:
                orders = self.client.get_open_orders()
                logger.info(f"Retrieved {len(orders)} total open orders")

            return orders
        except ClientError as e:
            logger.error(f"Client error retrieving open orders: {str(e)}")
            raise APIRequestError(f"Failed to retrieve open orders: {str(e)}")
        except ServerError as e:
            logger.error(f"Server error retrieving open orders: {str(e)}")
            raise APIRequestError(f"Failed to retrieve open orders: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected error retrieving open orders: {str(e)}")
            raise APIRequestError(f"Unexpected error retrieving open orders: {str(e)}")

    def cancel_order(self, symbol: str, order_id: int) -> Dict[str, Any]:
        """
        Cancel an open order.

        Args:
            symbol: Trading pair symbol
            order_id: Order ID to cancel

        Returns:
            dict: Cancellation response

        Raises:
            APIRequestError: If cancellation fails
        """
        if not self.is_connected():
            raise BinanceConnectionError("Not connected to Binance API")

        try:
            response = self.client.cancel_order(symbol=symbol, orderId=order_id)
            logger.info(f"Order cancelled successfully: {order_id}")
            return response
        except ClientError as e:
            logger.error(f"Client error cancelling order: {str(e)}")
            raise APIRequestError(f"Failed to cancel order: {str(e)}")
        except ServerError as e:
            logger.error(f"Server error cancelling order: {str(e)}")
            raise APIRequestError(f"Failed to cancel order: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected error cancelling order: {str(e)}")
            raise APIRequestError(f"Unexpected error cancelling order: {str(e)}")
