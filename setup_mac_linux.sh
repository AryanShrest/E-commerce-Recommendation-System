#!/bin/bash

echo "===================================="
echo "E-Commerce Recommendation System"
echo "Virtual Environment Setup (Mac/Linux)"
echo "===================================="
echo ""

echo "[1/4] Creating virtual environment..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create virtual environment"
    echo "Make sure Python 3.8+ is installed"
    exit 1
fi
echo "✓ Virtual environment created"
echo ""

echo "[2/4] Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to activate virtual environment"
    exit 1
fi
echo "✓ Virtual environment activated"
echo ""

echo "[3/4] Upgrading pip..."
pip install --upgrade pip
echo "✓ Pip upgraded"
echo ""

echo "[4/4] Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo "✓ Dependencies installed"
echo ""

echo "===================================="
echo "Setup Complete! ✓"
echo "===================================="
echo ""
echo "Next steps:"
echo "  1. Virtual environment is now active"
echo "  2. Run: python data_generator.py (to generate data)"
echo "  3. Run: python gui_app.py (to start the application)"
echo ""
echo "To activate virtual environment later:"
echo "  source venv/bin/activate"
echo ""
