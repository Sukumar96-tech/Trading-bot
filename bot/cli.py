"""
Command-line interface for the trading bot.
Handles argument parsing and CLI interactions.
"""

import argparse
import sys
from typing import Optional
from bot.client import BinanceFuturesClient
from bot.orders import OrderManager
from bot.logging_config import logger
from bot.utils import print_error_message, print_success_message, print_info_message
from bot.exceptions import (
    TradingBotException,
    BinanceConnectionError,
    InvalidCredentialsError,
    OrderPlacementError,
)


class TradingBotCLI:
    """
    Command-line interface for the trading bot.
    Handles argument parsing and delegates to OrderManager.
    """

    def __init__(self) -> None:
        """Initialize CLI with Binance client and order manager."""
        self.client: Optional[BinanceFuturesClient] = None
        self.order_manager: Optional[OrderManager] = None

    def initialize(self) -> bool:
        """
        Initialize Binance connection and order manager.

        Returns:
            bool: True if initialization successful
        """
        try:
            print_info_message("🔗 Connecting to Binance Futures Testnet...")
            self.client = BinanceFuturesClient()
            self.client.connect()
            self.order_manager = OrderManager(self.client)
            print_success_message("✓ Connected successfully!\n")
            return True
        except InvalidCredentialsError as e:
            logger.error(f"Credentials error: {str(e)}")
            print_error_message(f"❌ Credentials Error: {str(e)}")
            return False
        except BinanceConnectionError as e:
            logger.error(f"Connection error: {str(e)}")
            print_error_message(f"❌ Connection Error: {str(e)}")
            return False
        except Exception as e:
            logger.error(f"Initialization error: {str(e)}")
            print_error_message(f"❌ Initialization Error: {str(e)}")
            return False

    def create_parser(self) -> argparse.ArgumentParser:
        """
        Create and configure argument parser.

        Returns:
            argparse.ArgumentParser: Configured parser
        """
        parser = argparse.ArgumentParser(
            description="Binance Futures Testnet Trading Bot - Place orders on USDT-M Futures",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  # Place a MARKET order
  python main.py MARKET --symbol BTCUSDT --side BUY --quantity 0.01
  
  # Place a LIMIT order
  python main.py LIMIT --symbol BTCUSDT --side SELL --quantity 0.01 --price 50000
  
  # Get order status
  python main.py STATUS --symbol BTCUSDT --order-id 123456789
  
  # Cancel an order
  python main.py CANCEL --symbol BTCUSDT --order-id 123456789
  
  # Get all open orders
  python main.py ORDERS --symbol BTCUSDT
            """,
        )

        # Subparsers for different commands
        subparsers = parser.add_subparsers(dest="command", help="Command to execute")

        # MARKET order subcommand
        market_parser = subparsers.add_parser(
            "MARKET",
            help="Place a MARKET order"
        )
        market_parser.add_argument(
            "--symbol",
            required=True,
            help="Trading pair symbol (e.g., BTCUSDT)"
        )
        market_parser.add_argument(
            "--side",
            required=True,
            choices=["BUY", "SELL"],
            help="Order side"
        )
        market_parser.add_argument(
            "--quantity",
            required=True,
            type=str,
            help="Order quantity"
        )

        # LIMIT order subcommand
        limit_parser = subparsers.add_parser(
            "LIMIT",
            help="Place a LIMIT order"
        )
        limit_parser.add_argument(
            "--symbol",
            required=True,
            help="Trading pair symbol (e.g., BTCUSDT)"
        )
        limit_parser.add_argument(
            "--side",
            required=True,
            choices=["BUY", "SELL"],
            help="Order side"
        )
        limit_parser.add_argument(
            "--quantity",
            required=True,
            type=str,
            help="Order quantity"
        )
        limit_parser.add_argument(
            "--price",
            required=True,
            type=str,
            help="Limit price"
        )

        # Get order status subcommand
        status_parser = subparsers.add_parser(
            "STATUS",
            help="Get order status"
        )
        status_parser.add_argument(
            "--symbol",
            required=True,
            help="Trading pair symbol"
        )
        status_parser.add_argument(
            "--order-id",
            required=True,
            type=int,
            help="Order ID"
        )

        # Cancel order subcommand
        cancel_parser = subparsers.add_parser(
            "CANCEL",
            help="Cancel an open order"
        )
        cancel_parser.add_argument(
            "--symbol",
            required=True,
            help="Trading pair symbol"
        )
        cancel_parser.add_argument(
            "--order-id",
            required=True,
            type=int,
            help="Order ID to cancel"
        )

        # Get open orders subcommand
        orders_parser = subparsers.add_parser(
            "ORDERS",
            help="Get all open orders"
        )
        orders_parser.add_argument(
            "--symbol",
            required=False,
            help="Optional: filter by symbol"
        )

        return parser

    def handle_market_order(self, args: argparse.Namespace) -> bool:
        """
        Handle MARKET order placement.

        Args:
            args: Parsed arguments

        Returns:
            bool: True if successful
        """
        try:
            self.order_manager.place_market_order(
                symbol=args.symbol,
                side=args.side,
                quantity=float(args.quantity)
            )
            return True
        except OrderPlacementError as e:
            print_error_message(f"❌ Order Placement Error: {str(e)}")
            logger.error(f"Market order error: {str(e)}")
            return False
        except ValueError:
            print_error_message("❌ Invalid quantity format")
            return False
        except Exception as e:
            print_error_message(f"❌ Unexpected Error: {str(e)}")
            logger.error(f"Unexpected error: {str(e)}")
            return False

    def handle_limit_order(self, args: argparse.Namespace) -> bool:
        """
        Handle LIMIT order placement.

        Args:
            args: Parsed arguments

        Returns:
            bool: True if successful
        """
        try:
            self.order_manager.place_limit_order(
                symbol=args.symbol,
                side=args.side,
                quantity=float(args.quantity),
                price=float(args.price)
            )
            return True
        except OrderPlacementError as e:
            print_error_message(f"❌ Order Placement Error: {str(e)}")
            logger.error(f"Limit order error: {str(e)}")
            return False
        except ValueError:
            print_error_message("❌ Invalid quantity or price format")
            return False
        except Exception as e:
            print_error_message(f"❌ Unexpected Error: {str(e)}")
            logger.error(f"Unexpected error: {str(e)}")
            return False

    def handle_status(self, args: argparse.Namespace) -> bool:
        """
        Handle order status query.

        Args:
            args: Parsed arguments

        Returns:
            bool: True if successful
        """
        try:
            self.order_manager.get_order_status(
                symbol=args.symbol,
                order_id=args.order_id
            )
            return True
        except OrderPlacementError as e:
            print_error_message(f"❌ Query Error: {str(e)}")
            logger.error(f"Status query error: {str(e)}")
            return False
        except Exception as e:
            print_error_message(f"❌ Unexpected Error: {str(e)}")
            logger.error(f"Unexpected error: {str(e)}")
            return False

    def handle_cancel(self, args: argparse.Namespace) -> bool:
        """
        Handle order cancellation.

        Args:
            args: Parsed arguments

        Returns:
            bool: True if successful
        """
        try:
            self.order_manager.cancel_order(
                symbol=args.symbol,
                order_id=args.order_id
            )
            return True
        except OrderPlacementError as e:
            print_error_message(f"❌ Cancellation Error: {str(e)}")
            logger.error(f"Cancel error: {str(e)}")
            return False
        except Exception as e:
            print_error_message(f"❌ Unexpected Error: {str(e)}")
            logger.error(f"Unexpected error: {str(e)}")
            return False

    def handle_orders(self, args: argparse.Namespace) -> bool:
        """
        Handle open orders query.

        Args:
            args: Parsed arguments

        Returns:
            bool: True if successful
        """
        try:
            symbol = getattr(args, "symbol", None)
            orders = self.client.get_open_orders(symbol=symbol)

            print("\n" + "=" * 60)
            print("📋 OPEN ORDERS")
            if symbol:
                print(f"Symbol: {symbol}")
            print("=" * 60)

            if not orders:
                print("No open orders found.")
            else:
                for i, order in enumerate(orders, 1):
                    print(f"\nOrder {i}:")
                    print(f"  Order ID:    {order.get('orderId')}")
                    print(f"  Symbol:      {order.get('symbol')}")
                    print(f"  Side:        {order.get('side')}")
                    print(f"  Type:        {order.get('type')}")
                    print(f"  Quantity:    {order.get('origQty')}")
                    print(f"  Price:       {order.get('price')}")
                    print(f"  Status:      {order.get('status')}")

            print("=" * 60 + "\n")
            return True

        except Exception as e:
            print_error_message(f"❌ Error retrieving orders: {str(e)}")
            logger.error(f"Orders query error: {str(e)}")
            return False

    def run(self, args: Optional[list] = None) -> int:
        """
        Run the trading bot CLI.

        Args:
            args: Optional command-line arguments (for testing)

        Returns:
            int: Exit code (0 for success, 1 for failure)
        """
        # Initialize connection
        if not self.initialize():
            logger.error("Failed to initialize bot")
            return 1

        # Parse arguments
        parser = self.create_parser()

        if args is None:
            args = sys.argv[1:]

        if not args:
            parser.print_help()
            return 0

        parsed_args = parser.parse_args(args)

        # Handle commands
        if parsed_args.command == "MARKET":
            success = self.handle_market_order(parsed_args)
        elif parsed_args.command == "LIMIT":
            success = self.handle_limit_order(parsed_args)
        elif parsed_args.command == "STATUS":
            success = self.handle_status(parsed_args)
        elif parsed_args.command == "CANCEL":
            success = self.handle_cancel(parsed_args)
        elif parsed_args.command == "ORDERS":
            success = self.handle_orders(parsed_args)
        else:
            parser.print_help()
            return 0

        return 0 if success else 1


def main(args: Optional[list] = None) -> int:
    """
    Main entry point for the CLI.

    Args:
        args: Optional command-line arguments

    Returns:
        int: Exit code
    """
    cli = TradingBotCLI()
    return cli.run(args)
