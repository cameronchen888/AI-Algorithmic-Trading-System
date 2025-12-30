AI Algorithmic Trading System

A Python-based AI trading system that trains machine learning models, backtests strategies, and executes paper trades with Alpaca API.  
This project demonstrates real-world application of machine learning, quantitative finance, and software engineering best practices.

-------------------------------------------------------------------------------
Table of Contents

- Overview
- Features
- Architecture
- Installation
- Usage
- Configuration
- Ethics & Legal
- Future Improvements
- Author

-------------------------------------------------------------------------------
Overview

This system uses historical market data, technical indicators, and AI models to generate trading signals.  
It includes:

- Automated model training
- Backtesting with transaction costs and slippage
- Paper trading with stop-loss, position sizing, and max daily loss limits
- Email notifications for trades, errors, and stop-loss events

All trades are simulated using Alpaca paper accounts, making this system safe and ethical for learning or research purposes.

-------------------------------------------------------------------------------
Features

- Multi-Ticker Support: Run strategy on multiple stocks (configurable)
- Machine Learning Models: Random Forest classifier predicts buy/sell signals
- Technical Indicators: Moving averages used for feature engineering
- Risk Management: Stop-loss, max daily loss, and position sizing
- Logging & Notifications: Console logs + optional email alerts
- Scheduler: Runs automatically at market open (9:35 AM US/Eastern)
- Extensible: Easy to add more indicators, models, or trading rules

-------------------------------------------------------------------------------
Architecture

AI-Algorithmic-Trading-System/
│
├── README.txt
├── requirements.txt          # All dependencies
├── run.sh                    # Linux/macOS setup & run script ------ These both create a virtual environment, activates it,
├── run.bat                   # Windows setup & run script----------- installs all dependencies, and runs the AI trading scheduler.
├── config.py                 # Configurable parameters (tickers, API keys, risk settings)
│
├── main.py                   # Entry point; starts scheduler
├── scheduler.py              # Daily run + scheduling loop
│
├── data_fetcher.py           # Fetches historical market data & computes indicators
├── model.py                  # Trains, saves, loads ML models
├── backtester.py             # Backtests strategies per ticker
├── paper_trader.py           # Executes paper trades with Alpaca API
├── utils.py                  # Email notifications & helper functions
│
└── daily_pl.json             # Tracks daily P&L (auto-created by paper_trader)

-------------------------------------------------------------------------------
Installation

1. Clone the repo:

git clone <repo-url>
cd <repo-folder>

2. Create a virtual environment and activate it:

python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

3. Install dependencies:

pip install -r requirements.txt

4. Set environment variables for Alpaca API keys:

export ALPACA_API_KEY="your_key"
export ALPACA_SECRET_KEY="your_secret"

NOTE:
- Environment variables: Make sure ALPACA_API_KEY and ALPACA_SECRET_KEY are set.
- Email: Configure EMAIL_ADDRESS, EMAIL_PASSWORD, and EMAIL_TO in config.py for notifications.
- Safe defaults: Paper trading only, no real money is used.

-------------------------------------------------------------------------------
Usage

1. Run the AI trading system scheduler:

python main.py

2. The scheduler will automatically:

- Train models for all configured tickers
- Backtest strategies
- Execute paper trades
- Repeat daily at 9:35 AM US/Eastern

3. Optional: Manually test daily run in main.py:

daily_run()  # Uncomment in main.py

-------------------------------------------------------------------------------
Configuration

Modify config.py to adjust:

- Tickers: TICKERS = ["AAPL", "MSFT", "GOOG"]
- Risk management: STOP_LOSS_PERCENT, MAX_DAILY_LOSS, POSITION_SIZE_PERCENT
- Moving averages: MOVING_AVERAGE_SHORT, MOVING_AVERAGE_LONG
- Email notifications: EMAIL_ADDRESS, EMAIL_PASSWORD, EMAIL_TO

-------------------------------------------------------------------------------
Ethics & Legal

- Paper trading only: No real money is used unless you modify the code.
- Legal compliance: Follows Alpaca API terms.
- Risk management: Max daily loss and stop-loss ensure safe simulations.

Do not use for live trading without thorough testing and understanding of financial risk.

-------------------------------------------------------------------------------
Future Improvements

- Add more technical indicators (RSI, MACD, Bollinger Bands)
- Support multiple ML models or LSTM for sequential data
- Implement logging to file for historical performance tracking
- Enable multi-recipient email notifications
- Add live data visualization dashboard

-------------------------------------------------------------------------------

Code Dependencies

# Data fetching and manipulation
pandas>=1.5.0
yfinance>=0.2.26

# Machine learning
scikit-learn>=1.3.0
joblib>=1.3.1

# Alpaca API
alpaca-trade-api>=5.0.0

# Scheduling
schedule>=1.2.0
pytz>=2025.1

# Email utilities

The email utilities (smtplib, email) are built-in Python modules, so no need to install them.

If you want to ensure Python version compatibility, it’s recommended to use Python 3.11+ for best support with these packages.

Save this as requirements.txt in your project root, then install with:

- pip install -r requirements.txt


-------------------------------------------------------------------------------
Author

Cameron Chen – CS student passionate about AI, finance, and software engineering.