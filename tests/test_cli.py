"""
Unit tests for CLI module.
Tests argument parsing and command handling.
"""

import unittest
from unittest.mock import patch, Mock, MagicMock
from bot.cli import TradingBotCLI, main


class TestTradingBotCLI(unittest.TestCase):
    """Test cases for TradingBotCLI class."""

    def setUp(self):
        """Set up test fixtures."""
        self.cli = TradingBotCLI()

    @patch("bot.cli.BinanceFuturesClient")
    def test_initialize_success(self, mock_client_class):
        """Test successful initialization."""
        mock_client = MagicMock()
        mock_client_class.return_value = mock_client

        result = self.cli.initialize()

        self.assertTrue(result)
        self.assertIsNotNone(self.cli.client)
        self.assertIsNotNone(self.cli.order_manager)
        mock_client.connect.assert_called_once()

    @patch("bot.cli.BinanceFuturesClient")
    def test_initialize_connection_failure(self, mock_client_class):
        """Test initialization with connection failure."""
        from bot.exceptions import InvalidCredentialsError

        mock_client = MagicMock()
        mock_client.connect.side_effect = InvalidCredentialsError("Invalid credentials")
        mock_client_class.return_value = mock_client

        result = self.cli.initialize()

        self.assertFalse(result)

    def test_create_parser(self):
        """Test argument parser creation."""
        parser = self.cli.create_parser()

        self.assertIsNotNone(parser)
        # Test that parser has expected subparsers
        self.assertTrue(hasattr(parser, "_subparsers"))

    def test_parser_market_order_args(self):
        """Test parser accepts MARKET order arguments."""
        parser = self.cli.create_parser()

        args = parser.parse_args([
            "MARKET",
            "--symbol", "BTCUSDT",
            "--side", "BUY",
            "--quantity", "0.01"
        ])

        self.assertEqual(args.command, "MARKET")
        self.assertEqual(args.symbol, "BTCUSDT")
        self.assertEqual(args.side, "BUY")
        self.assertEqual(args.quantity, "0.01")

    def test_parser_limit_order_args(self):
        """Test parser accepts LIMIT order arguments."""
        parser = self.cli.create_parser()

        args = parser.parse_args([
            "LIMIT",
            "--symbol", "BTCUSDT",
            "--side", "SELL",
            "--quantity", "0.01",
            "--price", "50000"
        ])

        self.assertEqual(args.command, "LIMIT")
        self.assertEqual(args.symbol, "BTCUSDT")
        self.assertEqual(args.side, "SELL")
        self.assertEqual(args.quantity, "0.01")
        self.assertEqual(args.price, "50000")

    def test_parser_status_args(self):
        """Test parser accepts STATUS arguments."""
        parser = self.cli.create_parser()

        args = parser.parse_args([
            "STATUS",
            "--symbol", "BTCUSDT",
            "--order-id", "123456789"
        ])

        self.assertEqual(args.command, "STATUS")
        self.assertEqual(args.symbol, "BTCUSDT")
        self.assertEqual(args.order_id, 123456789)

    def test_parser_cancel_args(self):
        """Test parser accepts CANCEL arguments."""
        parser = self.cli.create_parser()

        args = parser.parse_args([
            "CANCEL",
            "--symbol", "BTCUSDT",
            "--order-id", "987654321"
        ])

        self.assertEqual(args.command, "CANCEL")
        self.assertEqual(args.symbol, "BTCUSDT")
        self.assertEqual(args.order_id, 987654321)

    def test_parser_orders_args(self):
        """Test parser accepts ORDERS arguments."""
        parser = self.cli.create_parser()

        args = parser.parse_args([
            "ORDERS",
            "--symbol", "BTCUSDT"
        ])

        self.assertEqual(args.command, "ORDERS")
        self.assertEqual(args.symbol, "BTCUSDT")

    @patch("bot.cli.TradingBotCLI.initialize")
    @patch("bot.cli.TradingBotCLI.handle_market_order")
    def test_handle_market_order_called(self, mock_handle, mock_init):
        """Test market order handler is called."""
        mock_init.return_value = True
        mock_handle.return_value = True

        self.cli.initialize = mock_init
        self.cli.handle_market_order = mock_handle

        exit_code = self.cli.run(["MARKET", "--symbol", "BTCUSDT", "--side", "BUY", "--quantity", "0.01"])

        mock_handle.assert_called_once()

    def test_market_order_validation_error(self):
        """Test market order handler with validation error."""
        from bot.exceptions import OrderPlacementError

        self.cli.order_manager = Mock()
        self.cli.order_manager.place_market_order.side_effect = OrderPlacementError("Invalid input")

        args = Mock()
        args.symbol = "BTCUSDT"
        args.side = "BUY"
        args.quantity = "-0.01"  # Invalid negative quantity

        result = self.cli.handle_market_order(args)

        self.assertFalse(result)

    def test_limit_order_validation_error(self):
        """Test limit order handler with validation error."""
        from bot.exceptions import OrderPlacementError

        self.cli.order_manager = Mock()
        self.cli.order_manager.place_limit_order.side_effect = OrderPlacementError("Invalid input")

        args = Mock()
        args.symbol = "BTCUSDT"
        args.side = "BUY"
        args.quantity = "0.01"
        args.price = "0"  # Invalid zero price

        result = self.cli.handle_limit_order(args)

        self.assertFalse(result)


class TestCLICommands(unittest.TestCase):
    """Test CLI command handling."""

    @patch("bot.cli.BinanceFuturesClient")
    def test_market_order_command(self, mock_client_class):
        """Test MARKET order command execution."""
        mock_client = MagicMock()
        mock_client.connect.return_value = None
        mock_client_class.return_value = mock_client

        cli = TradingBotCLI()

        # Mock the order placement
        with patch("bot.cli.OrderManager") as mock_om_class:
            mock_om = MagicMock()
            mock_om_class.return_value = mock_om
            mock_om.place_market_order.return_value = {"orderId": 123}

            cli.client = mock_client
            cli.order_manager = mock_om

            args = Mock()
            args.symbol = "BTCUSDT"
            args.side = "BUY"
            args.quantity = "0.01"

            result = cli.handle_market_order(args)

            self.assertTrue(result)
            mock_om.place_market_order.assert_called_once()

    @patch("bot.cli.BinanceFuturesClient")
    def test_status_command(self, mock_client_class):
        """Test STATUS command execution."""
        mock_client = MagicMock()
        mock_client.connect.return_value = None
        mock_client_class.return_value = mock_client

        cli = TradingBotCLI()

        with patch("bot.cli.OrderManager") as mock_om_class:
            mock_om = MagicMock()
            mock_om_class.return_value = mock_om
            mock_om.get_order_status.return_value = {"orderId": 123, "status": "FILLED"}

            cli.client = mock_client
            cli.order_manager = mock_om

            args = Mock()
            args.symbol = "BTCUSDT"
            args.order_id = 123456789

            result = cli.handle_status(args)

            self.assertTrue(result)
            mock_om.get_order_status.assert_called_once()

    @patch("bot.cli.BinanceFuturesClient")
    def test_cancel_command(self, mock_client_class):
        """Test CANCEL command execution."""
        mock_client = MagicMock()
        mock_client.connect.return_value = None
        mock_client_class.return_value = mock_client

        cli = TradingBotCLI()

        with patch("bot.cli.OrderManager") as mock_om_class:
            mock_om = MagicMock()
            mock_om_class.return_value = mock_om
            mock_om.cancel_order.return_value = {"orderId": 123, "status": "CANCELED"}

            cli.client = mock_client
            cli.order_manager = mock_om

            args = Mock()
            args.symbol = "BTCUSDT"
            args.order_id = 123456789

            result = cli.handle_cancel(args)

            self.assertTrue(result)
            mock_om.cancel_order.assert_called_once()


class TestMainFunction(unittest.TestCase):
    """Test main entry point."""

    @patch("bot.cli.TradingBotCLI")
    def test_main_function(self, mock_cli_class):
        """Test main function execution."""
        mock_cli = MagicMock()
        mock_cli.run.return_value = 0
        mock_cli_class.return_value = mock_cli

        exit_code = main(["MARKET", "--symbol", "BTCUSDT", "--side", "BUY", "--quantity", "0.01"])

        self.assertEqual(exit_code, 0)


if __name__ == "__main__":
    unittest.main()
