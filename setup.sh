#!/bin/bash

# Setup script for Binance Futures Trading Bot
# This script sets up the virtual environment and installs dependencies

echo "=========================================="
echo "Binance Trading Bot - Setup Script"
echo "=========================================="
echo ""

# Check if Python is installed
echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1-2)
echo "✓ Python $PYTHON_VERSION found"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ -d "venv" ]; then
    echo "Virtual environment already exists. Skipping creation..."
else
    python3 -m venv venv
    if [ $? -eq 0 ]; then
        echo "✓ Virtual environment created"
    else
        echo "❌ Failed to create virtual environment"
        exit 1
    fi
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
if [ $? -eq 0 ]; then
    echo "✓ Virtual environment activated"
else
    echo "❌ Failed to activate virtual environment"
    exit 1
fi
echo ""

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip
if [ $? -eq 0 ]; then
    echo "✓ pip upgraded"
else
    echo "❌ Failed to upgrade pip"
    exit 1
fi
echo ""

# Install dependencies
echo "Installing dependencies from requirements.txt..."
pip install -r requirements.txt
if [ $? -eq 0 ]; then
    echo "✓ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi
echo ""

# Create .env from .env.example if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file from .env.example..."
    cp .env.example .env
    if [ $? -eq 0 ]; then
        echo "✓ .env file created"
        echo "⚠️  Please edit .env and add your Binance API credentials"
    else
        echo "❌ Failed to create .env file"
        exit 1
    fi
else
    echo "✓ .env file already exists"
fi
echo ""

# Create logs directory if it doesn't exist
if [ ! -d "logs" ]; then
    mkdir logs
    echo "✓ Created logs directory"
else
    echo "✓ logs directory already exists"
fi
echo ""

# Run tests
echo "Running tests to verify installation..."
python -m pytest tests/ -v --tb=short 2>/dev/null
if [ $? -eq 0 ]; then
    echo "✓ All tests passed"
else
    echo "⚠️  Some tests failed or pytest is not configured"
fi
echo ""

echo "=========================================="
echo "✓ Setup completed successfully!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Edit .env file with your Binance API credentials"
echo "2. Activate virtual environment: source venv/bin/activate"
echo "3. Run the bot: python main.py --help"
echo ""
echo "Example commands:"
echo "  python main.py MARKET --symbol BTCUSDT --side BUY --quantity 0.01"
echo "  python main.py LIMIT --symbol BTCUSDT --side SELL --quantity 0.01 --price 50000"
echo ""
