# Binance Futures Testnet Trading Bot

A production-grade Python trading bot for placing orders on **Binance Futures Testnet (USDT-M Futures)**. Fully functional, modular, well-documented, and ready for learning, testing, and portfolio presentation.

## 🎯 Features

- **CLI Interface**: Easy-to-use command-line interface with clear help messages
- **Order Types**: Support for MARKET and LIMIT orders
- **Testnet Trading**: Trade on Binance Futures Testnet with no real money risk
- **USDT-M Futures Only**: Uses official Binance USDT-Margined Futures API
- **Input Validation**: Comprehensive validation for symbols, sides, quantities, and prices
- **Error Handling**: Robust error handling with custom exceptions and user-friendly messages
- **Logging**: Structured logging to file and console with rotation support
- **Retry Mechanism**: Automatic retry with exponential backoff for temporary failures
- **Colored Output**: Beautiful colored terminal output with formatting
- **Modular Architecture**: Clean, reusable components for easy extension
- **Type Hints**: Full type hints for better code quality and IDE support
- **Tests**: Comprehensive unit tests for validators, orders, and CLI
- **Documentation**: Complete README, docstrings, and examples

## 📋 Project Structure

```
trading_bot/
│
├── bot/                          # Main package directory
│   ├── __init__.py              # Package initialization
│   ├── client.py                # Binance Futures client wrapper
│   ├── orders.py                # Order placement logic
│   ├── validators.py            # Input validation
│   ├── logging_config.py        # Logging configuration
│   ├── config.py                # Configuration management
│   ├── constants.py             # Application constants
│   ├── exceptions.py            # Custom exceptions
│   ├── utils.py                 # Helper utilities
│   └── cli.py                   # CLI interface
│
├── logs/                        # Log storage directory
│   └── trading.log             # Application logs
│
├── examples/                    # Example files
│   ├── market_order_example.txt # MARKET order examples
│   └── limit_order_example.txt  # LIMIT order examples
│
├── tests/                       # Test suite
│   ├── test_validators.py      # Validator tests
│   ├── test_orders.py          # Order logic tests
│   └── test_cli.py             # CLI tests
│
├── main.py                      # Application entry point
├── requirements.txt             # Python dependencies
├── .env.example                # Example environment variables
├── .gitignore                  # Git ignore rules
├── README.md                   # This file
└── setup.sh                    # Setup script
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git (optional, for cloning)
- Binance Futures Testnet account

### 1. Create Virtual Environment

```bash
# On Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up Environment Variables

Copy the example file and add your credentials:

```bash
# Copy example file
cp .env.example .env

# Edit .env and add your Binance API credentials:
# BINANCE_API_KEY=your_key_here
# BINANCE_API_SECRET=your_secret_here
```

### 4. Run the Bot

```bash
# MARKET order example
python main.py MARKET --symbol BTCUSDT --side BUY --quantity 0.01

# LIMIT order example
python main.py LIMIT --symbol BTCUSDT --side SELL --quantity 0.01 --price 50000

# Get order status
python main.py STATUS --symbol BTCUSDT --order-id 123456789

# View open orders
python main.py ORDERS --symbol BTCUSDT

# Cancel order
python main.py CANCEL --symbol BTCUSDT --order-id 123456789
```

## 🔐 Security Setup

### Binance Futures Testnet Account Setup

1. **Create Account**:
   - Go to https://testnet.binancefuture.com
   - No real money required (testnet only)
   - Sign up with email

2. **Claim Testnet Funds**:
   - After registration, claim free testnet USDT
   - Funds reset periodically

3. **Generate API Keys**:
   - Go to Account Settings > API Management
   - Create new API key
   - Set READ & TRADE permissions (NOT withdrawal)
   - Copy API Key and Secret

4. **Set Environment Variables**:
   ```
   BINANCE_API_KEY=your_api_key_here
   BINANCE_API_SECRET=your_api_secret_here
   ```

### Security Best Practices

```bash
# ✓ DO:
- Use environment variables (.env file)
- Add .env to .gitignore (never commit credentials)
- Use testnet for learning (no real money at risk)
- Rotate API keys regularly

# ✗ DON'T:
- Hardcode credentials in code
- Commit .env file to git
- Share API keys
- Use production API keys for testing
- Enable withdrawal permissions on API key
```

## 📝 Usage Guide

### Command Syntax

```bash
python main.py COMMAND [OPTIONS]
```

### Commands

#### 1. MARKET Order

Place a market order that executes immediately at the best available price.

```bash
python main.py MARKET --symbol SYMBOL --side SIDE --quantity QUANTITY
```

**Parameters**:
- `--symbol`: Trading pair (e.g., BTCUSDT)
- `--side`: BUY or SELL
- `--quantity`: Amount to trade

**Examples**:
```bash
# Buy 0.01 BTC at market price
python main.py MARKET --symbol BTCUSDT --side BUY --quantity 0.01

# Sell 0.05 ETH at market price
python main.py MARKET --symbol ETHUSDT --side SELL --quantity 0.05

# Buy 100 DOGE
python main.py MARKET --symbol DOGEUSDT --side BUY --quantity 100
```

#### 2. LIMIT Order

Place a limit order that waits for a specific price.

```bash
python main.py LIMIT --symbol SYMBOL --side SIDE --quantity QUANTITY --price PRICE
```

**Parameters**:
- `--symbol`: Trading pair (e.g., BTCUSDT)
- `--side`: BUY or SELL
- `--quantity`: Amount to trade
- `--price`: Limit price

**Examples**:
```bash
# Buy 0.01 BTC at $49,000
python main.py LIMIT --symbol BTCUSDT --side BUY --quantity 0.01 --price 49000

# Sell 0.05 ETH at $3,500
python main.py LIMIT --symbol ETHUSDT --side SELL --quantity 0.05 --price 3500

# Buy 50 BNB at $600
python main.py LIMIT --symbol BNBUSDT --side BUY --quantity 50 --price 600
```

#### 3. STATUS - Check Order Status

Query the status of a placed order.

```bash
python main.py STATUS --symbol SYMBOL --order-id ORDER_ID
```

**Example**:
```bash
python main.py STATUS --symbol BTCUSDT --order-id 1234567890
```

#### 4. CANCEL - Cancel Order

Cancel an open order.

```bash
python main.py CANCEL --symbol SYMBOL --order-id ORDER_ID
```

**Example**:
```bash
python main.py CANCEL --symbol BTCUSDT --order-id 1234567890
```

#### 5. ORDERS - View Open Orders

List all open orders for a symbol or all symbols.

```bash
# All open orders
python main.py ORDERS

# Open orders for specific symbol
python main.py ORDERS --symbol BTCUSDT
```

## ✅ Input Validation

The bot validates all inputs before sending to the API:

### Symbol Validation
- Minimum 4 characters
- Maximum 20 characters
- Alphanumeric only (e.g., BTCUSDT, ETHUSDT)

### Side Validation
- Must be BUY or SELL
- Case-insensitive (buy, BUY, Buy all work)

### Quantity Validation
- Must be positive number
- Minimum: 0.001
- Maximum: 10,000

### Price Validation (LIMIT only)
- Must be positive number
- Decimal format supported
- Required for LIMIT orders only

### Error Examples

```bash
# ✗ Invalid symbol (too short)
python main.py MARKET --symbol BTC --side BUY --quantity 0.01
# Error: Invalid symbol: BTC. Symbol too short (minimum 4 characters).

# ✗ Invalid quantity (zero)
python main.py MARKET --symbol BTCUSDT --side BUY --quantity 0
# Error: Invalid quantity: 0. Quantity must be greater than 0.

# ✗ Invalid side
python main.py MARKET --symbol BTCUSDT --side INVALID --quantity 0.01
# Error: Invalid side: INVALID. Must be one of ['BUY', 'SELL']

# ✗ Missing price for LIMIT order
python main.py LIMIT --symbol BTCUSDT --side BUY --quantity 0.01 --price ""
# Error: Price is required for LIMIT orders
```

## 📊 Example Outputs

### Successful MARKET Order

```
🔗 Connecting to Binance Futures Testnet...
✓ Connected successfully!

============================================================
📋 ORDER REQUEST SUMMARY
============================================================
Symbol:      BTCUSDT
Side:        BUY
Order Type:  MARKET
Quantity:    0.01
============================================================

============================================================
✓ ORDER PLACED SUCCESSFULLY
============================================================
orderId            : 1234567890
clientOrderId      : web_1609459200123
symbol             : BTCUSDT
side               : BUY
type               : MARKET
timeInForce        : GTC
quantity           : 0.01
price              : 0
executedQty        : 0.01
avgPrice           : 50000.5
status             : FILLED
updateTime         : 1609459200123
============================================================
```

### Successful LIMIT Order

```
🔗 Connecting to Binance Futures Testnet...
✓ Connected successfully!

============================================================
📋 ORDER REQUEST SUMMARY
============================================================
Symbol:      BTCUSDT
Side:        SELL
Order Type:  LIMIT
Quantity:    0.01
Price:       55000.0
============================================================

============================================================
✓ ORDER PLACED SUCCESSFULLY
============================================================
orderId            : 1234567891
clientOrderId      : web_1609459300123
symbol             : BTCUSDT
side               : SELL
type               : LIMIT
timeInForce        : GTC
quantity           : 0.01
price              : 55000
executedQty        : 0
avgPrice           : 0
status             : NEW
updateTime         : 1609459300123
============================================================
```

### Order Status Query

```
============================================================
📊 ORDER STATUS
============================================================
orderId            : 1234567890
clientOrderId      : web_1609459200123
symbol             : BTCUSDT
side               : BUY
type               : MARKET
timeInForce        : GTC
quantity           : 0.01
executedQty        : 0.01
avgPrice           : 50000.5
status             : FILLED
updateTime         : 1609459200123
============================================================
```

### Order Cancelled

```
============================================================
🛑 ORDER CANCELLED
============================================================
orderId            : 1234567891
clientOrderId      : web_1609459300123
symbol             : BTCUSDT
side               : SELL
type               : LIMIT
timeInForce        : GTC
quantity           : 0.01
price              : 55000
status             : CANCELED
============================================================
```

### Error Output

```
❌ Order Placement Error: Input validation failed: Invalid quantity: -0.01. 
   Quantity must be greater than 0.
```

## 📜 Logging

All bot activities are logged to `logs/trading.log`:

### What Gets Logged

```
- API connection attempts
- API credentials validation
- Order placement requests
- Order placement responses
- Order status queries
- Order cancellations
- Input validation results
- Retry attempts
- Errors and exceptions
- API errors and failures
- Timestamps for all events
```

### Log Format

```
2024-01-15 10:30:45,123 - trading_bot - INFO - Connected to Binance Futures Testnet. Server time: 1705318245123
2024-01-15 10:31:12,456 - trading_bot - INFO - Placing MARKET order: BUY 0.01 BTCUSDT
2024-01-15 10:31:13,789 - trading_bot - INFO - Market order response: {'orderId': 1234567890, ...}
2024-01-15 10:31:13,790 - trading_bot - INFO - Market order placed successfully: 1234567890
```

### Log File Rotation

- Logs are automatically rotated when they reach 5MB
- 5 backup log files are kept
- Old logs are archived as trading.log.1, trading.log.2, etc.

## 🔄 Error Handling

The bot includes comprehensive error handling:

### Connection Errors
```
Handled: Network timeouts, API unreachable, connection lost
Behavior: Retries with exponential backoff, friendly error message
```

### Validation Errors
```
Handled: Invalid symbols, sides, quantities, prices
Behavior: Prevents invalid API requests, shows validation error
```

### API Errors
```
Handled: Invalid credentials, insufficient balance, invalid orders
Behavior: Logs error details, displays user-friendly message
```

### Retry Mechanism
```
Max Retries: 3 attempts
Initial Delay: 1 second
Backoff Factor: 2x (doubles each retry)
Strategy: Exponential backoff to avoid overwhelming the API
```

## 🧪 Testing

### Run All Tests

```bash
# Using pytest (recommended)
pytest tests/

# Using unittest
python -m unittest discover tests/

# With coverage report
pytest --cov=bot tests/
```

### Run Specific Tests

```bash
# Test validators only
pytest tests/test_validators.py

# Test order logic
pytest tests/test_orders.py

# Test CLI
pytest tests/test_cli.py

# Single test
pytest tests/test_validators.py::TestInputValidator::test_validate_symbol_valid
```

### Test Coverage

```
test_validators.py    - 20+ test cases for input validation
test_orders.py        - 15+ test cases for order logic
test_cli.py           - 25+ test cases for CLI interface
```

## 🛠️ Architecture Overview

### Module Responsibilities

**config.py**
- Loads environment variables
- Manages API configuration
- Centralizes all settings

**constants.py**
- Defines valid values (sides, order types)
- Retry configurations
- API URLs
- Error messages

**exceptions.py**
- Custom exception classes
- Better error handling
- Specific error types

**validators.py**
- Input validation
- Symbol format checking
- Quantity/price validation
- Comprehensive error messages

**client.py**
- Binance API wrapper
- Connection management
- API request handling
- Error handling and retries

**orders.py**
- Business logic for orders
- Coordinates validation and API calls
- Response formatting
- Retry decoration

**utils.py**
- Helper functions
- Response formatting
- Colored output
- Retry decorators

**logging_config.py**
- Logging setup
- File and console handlers
- Log rotation
- Formatting

**cli.py**
- Command-line interface
- Argument parsing
- Command routing
- User-friendly output

## 💡 Code Quality

### Code Standards
- ✓ PEP 8 compliant
- ✓ Type hints throughout
- ✓ Comprehensive docstrings
- ✓ Clean error handling
- ✓ No hardcoded credentials

### Best Practices
- Modular design for reusability
- Separation of concerns
- DRY (Don't Repeat Yourself)
- Single responsibility principle
- Defensive programming

### Type Safety
```python
def place_market_order(
    self,
    symbol: str,
    side: str,
    quantity: float,
) -> Dict[str, Any]:
    """Type hints for all parameters and return values"""
```

## 🚨 Troubleshooting

### Connection Issues

**Problem**: "Failed to connect to Binance API"

**Solutions**:
1. Check internet connection
2. Verify API credentials in .env
3. Ensure API keys have correct permissions
4. Check if Testnet is accessible
5. Verify IP is not blocked (Binance restricts by IP sometimes)

### Validation Errors

**Problem**: "Invalid symbol: ABC"

**Solutions**:
1. Use correct symbol format (e.g., BTCUSDT, ETHUSDT)
2. Check symbol exists on Binance Futures
3. Use uppercase letters

### Order Not Filling

**Problem**: LIMIT order not filled

**Solutions**:
1. Verify price is reasonable (check current market price)
2. Cancel and retry with better price
3. Check if symbol has enough liquidity
4. Wait for market to reach your price

### Missing Credentials

**Problem**: "BINANCE_API_KEY and BINANCE_API_SECRET are required"

**Solutions**:
1. Create .env file from .env.example
2. Add your Binance API credentials
3. Verify .env file is in project root
4. Restart the bot

## 📚 Additional Resources

### Binance Documentation
- [Binance API Documentation](https://binance-docs.github.io/apidocs/)
- [Binance Futures API](https://binance-docs.github.io/apidocs/futures/en/)
- [Testnet Trading](https://testnet.binancefuture.com)

### Python Documentation
- [Python Official Docs](https://docs.python.org/3/)
- [Type Hints](https://www.python.org/dev/peps/pep-0484/)
- [Logging Module](https://docs.python.org/3/library/logging.html)

### Related Libraries
- [python-binance](https://github.com/sammchardy/python-binance)
- [python-dotenv](https://github.com/theskumar/python-dotenv)
- [click](https://click.palletsprojects.com/)

## 🔮 Future Improvements

Potential enhancements for the trading bot:

### Features
- [ ] Multiple order types (STOP_LOSS, TAKE_PROFIT)
- [ ] Advanced order conditions (If-Then-Else)
- [ ] Position sizing algorithms
- [ ] Risk management tools
- [ ] Portfolio tracking
- [ ] Order history analytics
- [ ] Trading strategies
- [ ] Backtesting engine
- [ ] WebSocket real-time updates
- [ ] Telegram/Discord notifications

### Performance
- [ ] Async API calls
- [ ] Connection pooling
- [ ] Caching mechanisms
- [ ] Database for order history

### User Experience
- [ ] GUI dashboard
- [ ] Order templates
- [ ] Keyboard shortcuts
- [ ] Configuration file management

## 📋 Assumptions & Limitations

### Assumptions
- Users have Binance Futures Testnet account
- Python 3.8+ is installed
- Internet connection is available
- Testnet API is accessible

### Limitations
- Testnet only (not for live trading)
- No market data streaming
- No advanced portfolio management
- Single-threaded execution
- No order history persistence beyond logs

## 👥 Contributing

### How to Contribute
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

### Guidelines
- Follow PEP 8 style guide
- Add tests for new features
- Update documentation
- Add type hints
- Write descriptive commit messages

## 📄 License

This project is provided as-is for educational purposes.

## 🤝 Support

### Getting Help

1. Check the troubleshooting section
2. Review example files
3. Check logs for error details
4. Verify configuration and credentials
5. Review test cases for usage examples

### Common Issues & Solutions

**Q: How do I get testnet funds?**
A: After signing up at testnet.binancefuture.com, go to Account Settings and claim testnet funds.

**Q: Why is my order not filling?**
A: LIMIT orders wait for the price. MARKET orders should fill immediately. Check if the price is reasonable.

**Q: Can I use live trading?**
A: This bot is configured for testnet only. Use at your own risk for live trading.

**Q: How do I reset my logs?**
A: Delete logs/trading.log file. A new one will be created automatically.

## 📞 Contact & Feedback

- Report bugs and issues
- Suggest improvements
- Share feedback and ideas
- Help improve documentation

## ✨ Credits

Built with ❤️ for the trading and fintech community.

---

**Happy Trading! 🚀**

*Disclaimer: This bot is for educational purposes. Always test thoroughly on testnet before any live trading. Trading cryptocurrencies carries risk - only trade with money you can afford to lose.*
