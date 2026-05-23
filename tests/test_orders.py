"""
Unit tests for order management.
Tests order placement logic and error handling.
"""

import unittest
from unittest.mock import Mock, patch, MagicMock
from bot.orders import OrderManager
from bot.exceptions import OrderPlacementError, ValidationError


class TestOrderManager(unittest.TestCase):
    """Test cases for OrderManager class."""

    def setUp(self):
        """Set up test fixtures."""
        self.mock_client = Mock()
        self.order_manager = OrderManager(self.mock_client)

    def test_place_market_order_success(self):
        """Test successful market order placement."""
        # Mock the client method
        self.mock_client.place_market_order.return_value = {
            "orderId": 123456789,
            "symbol": "BTCUSDT",
            "side": "BUY",
            "type": "MARKET",
            "origQty": "0.01",
            "executedQty": "0.01",
            "avgPrice": "50000",
            "status": "FILLED",
            "time": 1609459200000,
        }

        # Place market order
        result = self.order_manager.place_market_order(
            symbol="BTCUSDT",
            side="BUY",
            quantity=0.01,
            print_output=False
        )

        # Verify
        self.assertEqual(result["orderId"], 123456789)
        self.assertEqual(result["status"], "FILLED")
        self.mock_client.place_market_order.assert_called_once()

    def test_place_market_order_invalid_symbol(self):
        """Test market order placement with invalid symbol."""
        with self.assertRaises(OrderPlacementError):
            self.order_manager.place_market_order(
                symbol="BTC",
                side="BUY",
                quantity=0.01,
                print_output=False
            )

    def test_place_market_order_invalid_side(self):
        """Test market order placement with invalid side."""
        with self.assertRaises(OrderPlacementError):
            self.order_manager.place_market_order(
                symbol="BTCUSDT",
                side="INVALID",
                quantity=0.01,
                print_output=False
            )

    def test_place_market_order_invalid_quantity(self):
        """Test market order placement with invalid quantity."""
        with self.assertRaises(OrderPlacementError):
            self.order_manager.place_market_order(
                symbol="BTCUSDT",
                side="BUY",
                quantity=0,
                print_output=False
            )

    def test_place_limit_order_success(self):
        """Test successful limit order placement."""
        # Mock the client method
        self.mock_client.place_limit_order.return_value = {
            "orderId": 987654321,
            "symbol": "BTCUSDT",
            "side": "SELL",
            "type": "LIMIT",
            "origQty": "0.01",
            "executedQty": "0",
            "price": "55000",
            "status": "NEW",
            "time": 1609459200000,
        }

        # Place limit order
        result = self.order_manager.place_limit_order(
            symbol="BTCUSDT",
            side="SELL",
            quantity=0.01,
            price=55000.0,
            print_output=False
        )

        # Verify
        self.assertEqual(result["orderId"], 987654321)
        self.assertEqual(result["status"], "NEW")
        self.mock_client.place_limit_order.assert_called_once()

    def test_place_limit_order_missing_price(self):
        """Test limit order placement with missing price."""
        with self.assertRaises(OrderPlacementError):
            self.order_manager.place_limit_order(
                symbol="BTCUSDT",
                side="BUY",
                quantity=0.01,
                price=0,
                print_output=False
            )

    def test_place_limit_order_invalid_price(self):
        """Test limit order placement with invalid price."""
        with self.assertRaises(OrderPlacementError):
            self.order_manager.place_limit_order(
                symbol="BTCUSDT",
                side="BUY",
                quantity=0.01,
                price=-100.0,
                print_output=False
            )

    def test_get_order_status(self):
        """Test getting order status."""
        # Mock the client method
        self.mock_client.get_order.return_value = {
            "orderId": 123456789,
            "symbol": "BTCUSDT",
            "status": "FILLED",
            "executedQty": "0.01",
            "avgPrice": "50000",
        }

        # Get order status
        result = self.order_manager.get_order_status(
            symbol="BTCUSDT",
            order_id=123456789,
            print_output=False
        )

        # Verify
        self.assertEqual(result["status"], "FILLED")
        self.mock_client.get_order.assert_called_once()

    def test_cancel_order(self):
        """Test cancelling an order."""
        # Mock the client method
        self.mock_client.cancel_order.return_value = {
            "orderId": 123456789,
            "symbol": "BTCUSDT",
            "status": "CANCELED",
        }

        # Cancel order
        result = self.order_manager.cancel_order(
            symbol="BTCUSDT",
            order_id=123456789,
            print_output=False
        )

        # Verify
        self.assertEqual(result["status"], "CANCELED")
        self.mock_client.cancel_order.assert_called_once()


class TestOrderManagerIntegration(unittest.TestCase):
    """Integration tests for OrderManager."""

    def setUp(self):
        """Set up test fixtures."""
        self.mock_client = Mock()
        self.order_manager = OrderManager(self.mock_client)

    @patch("bot.orders.retry_on_failure")
    def test_retry_decorator_is_applied(self, mock_retry):
        """Test that retry decorator is applied to order methods."""
        # The retry decorator should be applied to place_market_order
        # This is a structure test to ensure the decorator exists
        self.assertTrue(hasattr(self.order_manager.place_market_order, "__wrapped__"))

    def test_market_order_with_all_validations(self):
        """Test market order with comprehensive validation."""
        self.mock_client.place_market_order.return_value = {
            "orderId": 123456789,
            "symbol": "ETHUSDT",
            "side": "BUY",
            "type": "MARKET",
            "origQty": "1",
            "executedQty": "1",
            "avgPrice": "3000",
            "status": "FILLED",
        }

        result = self.order_manager.place_market_order(
            symbol="ethusdt",  # lowercase should be converted
            side="buy",        # lowercase should be converted
            quantity=1.0,
            print_output=False
        )

        # Verify the client was called with uppercase values
        call_args = self.mock_client.place_market_order.call_args
        self.assertEqual(call_args[1]["symbol"], "ETHUSDT")
        self.assertEqual(call_args[1]["side"], "BUY")

    def test_limit_order_with_string_inputs(self):
        """Test limit order accepts string inputs from CLI."""
        self.mock_client.place_limit_order.return_value = {
            "orderId": 987654321,
            "symbol": "BTCUSDT",
            "side": "SELL",
            "type": "LIMIT",
            "origQty": "0.5",
            "price": "60000",
            "status": "NEW",
        }

        result = self.order_manager.place_limit_order(
            symbol="BTCUSDT",
            side="SELL",
            quantity=0.5,
            price=60000.0,
            print_output=False
        )

        self.assertEqual(result["orderId"], 987654321)


if __name__ == "__main__":
    unittest.main()
