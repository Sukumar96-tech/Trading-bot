"""
Input validation module for the trading bot.
Validates CLI arguments, order parameters, and API inputs before processing.
"""

import re
from typing import Tuple, Optional
from bot import constants
from bot.exceptions import ValidationError


class InputValidator:
    """
    Validates all user inputs and order parameters.
    Ensures data integrity before sending to Binance API.
    """

    @staticmethod
    def validate_symbol(symbol: str) -> str:
        """
        Validate and normalize symbol format.

        Args:
            symbol: Trading pair symbol (e.g., "BTCUSDT")

        Returns:
            str: Normalized symbol (uppercase)

        Raises:
            ValidationError: If symbol is invalid
        """
        if not symbol:
            raise ValidationError("Symbol cannot be empty")

        symbol = symbol.upper().strip()

        # Check symbol format: should contain only alphanumeric characters
        if not re.match(r"^[A-Z0-9]+$", symbol):
            raise ValidationError(f"Invalid symbol format: {symbol}. Symbol must contain only letters and numbers.")

        # Minimum symbol length check
        if len(symbol) < 4:
            raise ValidationError(f"Invalid symbol: {symbol}. Symbol too short (minimum 4 characters).")

        # Maximum symbol length check
        if len(symbol) > 20:
            raise ValidationError(f"Invalid symbol: {symbol}. Symbol too long (maximum 20 characters).")

        return symbol

    @staticmethod
    def validate_side(side: str) -> str:
        """
        Validate order side (BUY or SELL).

        Args:
            side: Order side

        Returns:
            str: Normalized side (uppercase)

        Raises:
            ValidationError: If side is invalid
        """
        if not side:
            raise ValidationError("Side cannot be empty")

        side = side.upper().strip()

        if side not in constants.VALID_SIDES:
            raise ValidationError(
                f"Invalid side: {side}. Must be one of {constants.VALID_SIDES}"
            )

        return side

    @staticmethod
    def validate_order_type(order_type: str) -> str:
        """
        Validate order type (MARKET or LIMIT).

        Args:
            order_type: Order type

        Returns:
            str: Normalized order type (uppercase)

        Raises:
            ValidationError: If order type is invalid
        """
        if not order_type:
            raise ValidationError("Order type cannot be empty")

        order_type = order_type.upper().strip()

        if order_type not in constants.VALID_ORDER_TYPES:
            raise ValidationError(
                f"Invalid order type: {order_type}. Must be one of {constants.VALID_ORDER_TYPES}"
            )

        return order_type

    @staticmethod
    def validate_quantity(quantity: str) -> float:
        """
        Validate order quantity.

        Args:
            quantity: Order quantity as string

        Returns:
            float: Validated quantity as float

        Raises:
            ValidationError: If quantity is invalid
        """
        if not quantity:
            raise ValidationError("Quantity cannot be empty")

        try:
            qty = float(quantity)
        except ValueError:
            raise ValidationError(f"Invalid quantity: {quantity}. Quantity must be a valid number.")

        if qty <= 0:
            raise ValidationError(f"Invalid quantity: {qty}. Quantity must be greater than 0.")

        if qty < constants.MIN_QUANTITY:
            raise ValidationError(
                f"Invalid quantity: {qty}. Quantity must be at least {constants.MIN_QUANTITY}."
            )

        if qty > constants.MAX_QUANTITY:
            raise ValidationError(
                f"Invalid quantity: {qty}. Quantity must not exceed {constants.MAX_QUANTITY}."
            )

        return qty

    @staticmethod
    def validate_price(price: str) -> float:
        """
        Validate order price.

        Args:
            price: Order price as string

        Returns:
            float: Validated price as float

        Raises:
            ValidationError: If price is invalid
        """
        if not price:
            raise ValidationError("Price cannot be empty")

        try:
            p = float(price)
        except ValueError:
            raise ValidationError(f"Invalid price: {price}. Price must be a valid number.")

        if p <= 0:
            raise ValidationError(f"Invalid price: {p}. Price must be greater than 0.")

        return p

    @staticmethod
    def validate_limit_order_inputs(
        symbol: str, side: str, quantity: str, price: str
    ) -> Tuple[str, str, float, float]:
        """
        Validate all inputs for LIMIT order.

        Args:
            symbol: Trading pair symbol
            side: Order side (BUY/SELL)
            quantity: Order quantity
            price: Order price

        Returns:
            Tuple of (symbol, side, quantity, price) all validated

        Raises:
            ValidationError: If any input is invalid
        """
        validated_symbol = InputValidator.validate_symbol(symbol)
        validated_side = InputValidator.validate_side(side)
        validated_quantity = InputValidator.validate_quantity(quantity)

        if not price:
            raise ValidationError("Price is required for LIMIT orders")

        validated_price = InputValidator.validate_price(price)

        return validated_symbol, validated_side, validated_quantity, validated_price

    @staticmethod
    def validate_market_order_inputs(
        symbol: str, side: str, quantity: str
    ) -> Tuple[str, str, float]:
        """
        Validate all inputs for MARKET order.

        Args:
            symbol: Trading pair symbol
            side: Order side (BUY/SELL)
            quantity: Order quantity

        Returns:
            Tuple of (symbol, side, quantity) all validated

        Raises:
            ValidationError: If any input is invalid
        """
        validated_symbol = InputValidator.validate_symbol(symbol)
        validated_side = InputValidator.validate_side(side)
        validated_quantity = InputValidator.validate_quantity(quantity)

        return validated_symbol, validated_side, validated_quantity
