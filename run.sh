#!/bin/bash

# ---------------------------
# AI Trading System Setup & Run
# ---------------------------

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt

# Run the scheduler
python main.py

# Make it executable
chmod +x run.sh
./run.sh