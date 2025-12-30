import os

# ---------------------------
# ALPACA API KEYS
# ---------------------------
ALPACA_API_KEY = os.getenv("ALPACA_API_KEY")
ALPACA_SECRET_KEY = os.getenv("ALPACA_SECRET_KEY")
BASE_URL = "https://paper-api.alpaca.markets"

# ---------------------------
# STOCK TICKERS
# ---------------------------
TICKERS = ["AAPL", "MSFT", "GOOG"]

# ---------------------------
# EMAIL CONFIG
# ---------------------------
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
EMAIL_TO = os.getenv("EMAIL_TO")

# ---------------------------
# ASSERT ENV VARIABLES
# ---------------------------
assert ALPACA_API_KEY is not None, "ALPACA_API_KEY not set in environment"
assert ALPACA_SECRET_KEY is not None, "ALPACA_SECRET_KEY not set in environment"
assert EMAIL_ADDRESS is not None, "EMAIL_ADDRESS not set in environment"
assert EMAIL_PASSWORD is not None, "EMAIL_PASSWORD not set in environment"
assert EMAIL_TO is not None, "EMAIL_TO not set in environment"

# ---------------------------
# TRADING PARAMETERS
# ---------------------------
START_DATE = "2022-01-01"
LOOKBACK_DAYS = 10
MOVING_AVERAGE_SHORT = 5
MOVING_AVERAGE_LONG = 20

# Risk management
STOP_LOSS_PERCENT = 0.02      # 2% stop-loss
MAX_DAILY_LOSS = 0.05         # max 5% loss per day
POSITION_SIZE_PERCENT = 0.1   # invest 10% of cash per trade
