"""
Unit tests for input validators.
Tests all validation functions with valid and invalid inputs.
"""

import unittest
from bot.validators import InputValidator
from bot.exceptions import ValidationError


class TestInputValidator(unittest.TestCase):
    """Test cases for InputValidator class."""

    def setUp(self):
        """Set up test fixtures."""
        self.validator = InputValidator()

    # Tests for validate_symbol
    def test_validate_symbol_valid(self):
        """Test symbol validation with valid symbols."""
        result = self.validator.validate_symbol("BTCUSDT")
        self.assertEqual(result, "BTCUSDT")

    def test_validate_symbol_lowercase(self):
        """Test symbol validation converts to uppercase."""
        result = self.validator.validate_symbol("btcusdt")
        self.assertEqual(result, "BTCUSDT")

    def test_validate_symbol_with_spaces(self):
        """Test symbol validation strips whitespace."""
        result = self.validator.validate_symbol("  BTCUSDT  ")
        self.assertEqual(result, "BTCUSDT")

    def test_validate_symbol_empty(self):
        """Test symbol validation with empty string."""
        with self.assertRaises(ValidationError):
            self.validator.validate_symbol("")

    def test_validate_symbol_too_short(self):
        """Test symbol validation with too short symbol."""
        with self.assertRaises(ValidationError):
            self.validator.validate_symbol("BTC")

    def test_validate_symbol_too_long(self):
        """Test symbol validation with too long symbol."""
        with self.assertRaises(ValidationError):
            self.validator.validate_symbol("A" * 21)

    def test_validate_symbol_invalid_characters(self):
        """Test symbol validation with invalid characters."""
        with self.assertRaises(ValidationError):
            self.validator.validate_symbol("BTC-USDT")

    # Tests for validate_side
    def test_validate_side_buy(self):
        """Test side validation with BUY."""
        result = self.validator.validate_side("BUY")
        self.assertEqual(result, "BUY")

    def test_validate_side_sell(self):
        """Test side validation with SELL."""
        result = self.validator.validate_side("SELL")
        self.assertEqual(result, "SELL")

    def test_validate_side_lowercase(self):
        """Test side validation converts to uppercase."""
        result = self.validator.validate_side("buy")
        self.assertEqual(result, "BUY")

    def test_validate_side_invalid(self):
        """Test side validation with invalid side."""
        with self.assertRaises(ValidationError):
            self.validator.validate_side("INVALID")

    def test_validate_side_empty(self):
        """Test side validation with empty string."""
        with self.assertRaises(ValidationError):
            self.validator.validate_side("")

    # Tests for validate_order_type
    def test_validate_order_type_market(self):
        """Test order type validation with MARKET."""
        result = self.validator.validate_order_type("MARKET")
        self.assertEqual(result, "MARKET")

    def test_validate_order_type_limit(self):
        """Test order type validation with LIMIT."""
        result = self.validator.validate_order_type("LIMIT")
        self.assertEqual(result, "LIMIT")

    def test_validate_order_type_lowercase(self):
        """Test order type validation converts to uppercase."""
        result = self.validator.validate_order_type("market")
        self.assertEqual(result, "MARKET")

    def test_validate_order_type_invalid(self):
        """Test order type validation with invalid type."""
        with self.assertRaises(ValidationError):
            self.validator.validate_order_type("INVALID")

    # Tests for validate_quantity
    def test_validate_quantity_valid(self):
        """Test quantity validation with valid quantity."""
        result = self.validator.validate_quantity("0.01")
        self.assertEqual(result, 0.01)

    def test_validate_quantity_integer(self):
        """Test quantity validation with integer."""
        result = self.validator.validate_quantity("100")
        self.assertEqual(result, 100.0)

    def test_validate_quantity_zero(self):
        """Test quantity validation rejects zero."""
        with self.assertRaises(ValidationError):
            self.validator.validate_quantity("0")

    def test_validate_quantity_negative(self):
        """Test quantity validation rejects negative."""
        with self.assertRaises(ValidationError):
            self.validator.validate_quantity("-10")

    def test_validate_quantity_invalid_format(self):
        """Test quantity validation with invalid format."""
        with self.assertRaises(ValidationError):
            self.validator.validate_quantity("abc")

    def test_validate_quantity_empty(self):
        """Test quantity validation with empty string."""
        with self.assertRaises(ValidationError):
            self.validator.validate_quantity("")

    def test_validate_quantity_too_large(self):
        """Test quantity validation with too large quantity."""
        with self.assertRaises(ValidationError):
            self.validator.validate_quantity("10001")

    # Tests for validate_price
    def test_validate_price_valid(self):
        """Test price validation with valid price."""
        result = self.validator.validate_price("50000")
        self.assertEqual(result, 50000.0)

    def test_validate_price_decimal(self):
        """Test price validation with decimal price."""
        result = self.validator.validate_price("50000.5")
        self.assertEqual(result, 50000.5)

    def test_validate_price_zero(self):
        """Test price validation rejects zero."""
        with self.assertRaises(ValidationError):
            self.validator.validate_price("0")

    def test_validate_price_negative(self):
        """Test price validation rejects negative."""
        with self.assertRaises(ValidationError):
            self.validator.validate_price("-100")

    def test_validate_price_invalid_format(self):
        """Test price validation with invalid format."""
        with self.assertRaises(ValidationError):
            self.validator.validate_price("abc")

    def test_validate_price_empty(self):
        """Test price validation with empty string."""
        with self.assertRaises(ValidationError):
            self.validator.validate_price("")

    # Tests for validate_market_order_inputs
    def test_validate_market_order_inputs_valid(self):
        """Test market order inputs validation with valid inputs."""
        symbol, side, quantity = self.validator.validate_market_order_inputs(
            "BTCUSDT", "BUY", "0.01"
        )
        self.assertEqual(symbol, "BTCUSDT")
        self.assertEqual(side, "BUY")
        self.assertEqual(quantity, 0.01)

    def test_validate_market_order_inputs_invalid_symbol(self):
        """Test market order inputs validation with invalid symbol."""
        with self.assertRaises(ValidationError):
            self.validator.validate_market_order_inputs("BTC", "BUY", "0.01")

    def test_validate_market_order_inputs_invalid_side(self):
        """Test market order inputs validation with invalid side."""
        with self.assertRaises(ValidationError):
            self.validator.validate_market_order_inputs("BTCUSDT", "INVALID", "0.01")

    def test_validate_market_order_inputs_invalid_quantity(self):
        """Test market order inputs validation with invalid quantity."""
        with self.assertRaises(ValidationError):
            self.validator.validate_market_order_inputs("BTCUSDT", "BUY", "0")

    # Tests for validate_limit_order_inputs
    def test_validate_limit_order_inputs_valid(self):
        """Test limit order inputs validation with valid inputs."""
        symbol, side, quantity, price = self.validator.validate_limit_order_inputs(
            "BTCUSDT", "SELL", "0.01", "50000"
        )
        self.assertEqual(symbol, "BTCUSDT")
        self.assertEqual(side, "SELL")
        self.assertEqual(quantity, 0.01)
        self.assertEqual(price, 50000.0)

    def test_validate_limit_order_inputs_missing_price(self):
        """Test limit order inputs validation with missing price."""
        with self.assertRaises(ValidationError):
            self.validator.validate_limit_order_inputs("BTCUSDT", "BUY", "0.01", "")

    def test_validate_limit_order_inputs_invalid_price(self):
        """Test limit order inputs validation with invalid price."""
        with self.assertRaises(ValidationError):
            self.validator.validate_limit_order_inputs("BTCUSDT", "BUY", "0.01", "0")


class TestValidationEdgeCases(unittest.TestCase):
    """Test edge cases and boundary conditions."""

    def setUp(self):
        """Set up test fixtures."""
        self.validator = InputValidator()

    def test_symbol_with_numbers(self):
        """Test symbol with letters and numbers."""
        result = self.validator.validate_symbol("BTC2USDT")
        self.assertEqual(result, "BTC2USDT")

    def test_quantity_at_minimum_boundary(self):
        """Test quantity at minimum boundary."""
        result = self.validator.validate_quantity("0.001")
        self.assertEqual(result, 0.001)

    def test_quantity_very_small(self):
        """Test quantity below minimum boundary."""
        with self.assertRaises(ValidationError):
            self.validator.validate_quantity("0.0001")

    def test_price_very_small(self):
        """Test very small price."""
        result = self.validator.validate_price("0.00000001")
        self.assertAlmostEqual(result, 0.00000001, places=8)

    def test_price_very_large(self):
        """Test very large price."""
        result = self.validator.validate_price("999999999")
        self.assertEqual(result, 999999999.0)


if __name__ == "__main__":
    unittest.main()
