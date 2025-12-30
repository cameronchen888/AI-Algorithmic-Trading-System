import schedule
import time
from datetime import datetime
import pytz
from typing import List

from config import TICKERS
from model import train_model
from paper_trader import paper_trade_all
from backtester import backtest_all
from utils import send_email  # optional notifications

# ---------------------------
# Timezone
# ---------------------------
EASTERN = pytz.timezone("US/Eastern")

# ---------------------------
# DAILY RUN FUNCTION
# ---------------------------
def daily_run() -> None:
    now = datetime.now(EASTERN).strftime("%Y-%m-%d %H:%M:%S %Z")
    print(f"[{now}] Starting daily run...")

    try:
        # Train models per ticker
        print(f"[{now}] Training models with latest data...")
        for ticker in TICKERS:
            try:
                train_model(ticker)
                print(f"[{datetime.now(EASTERN).strftime('%H:%M:%S')}] Model trained: {ticker}")
            except Exception as e:
                print(f"[{datetime.now(EASTERN).strftime('%H:%M:%S')}] Training failed for {ticker}: {e}")
                # send_email("Model Training Failed", f"{ticker}: {e}")

        # Backtest strategies
        print(f"[{datetime.now(EASTERN).strftime('%H:%M:%S')}] Backtesting strategies...")
        try:
            backtest_all()
        except Exception as e:
            print(f"[{datetime.now(EASTERN).strftime('%H:%M:%S')}] Backtesting failed: {e}")
            # send_email("Backtesting Failed", str(e))

        # Execute paper trades
        print(f"[{datetime.now(EASTERN).strftime('%H:%M:%S')}] Executing paper trades...")
        try:
            paper_trade_all()
        except Exception as e:
            print(f"[{datetime.now(EASTERN).strftime('%H:%M:%S')}] Paper trading failed: {e}")
            # send_email("Paper Trading Failed", str(e))

    except Exception as e:
        print(f"[{datetime.now(EASTERN).strftime('%H:%M:%S')}] Daily run error: {e}")
        # send_email("Scheduler Daily Run Error", str(e))

    print(f"[{datetime.now(EASTERN).strftime('%Y-%m-%d %H:%M:%S %Z')}] Daily run complete.\n")


# ---------------------------
# SCHEDULE DAILY RUN
# ---------------------------
for day in ["monday", "tuesday", "wednesday", "thursday", "friday"]:
    getattr(schedule.every(), day).at("09:35").do(daily_run)

print(f"[{datetime.now(EASTERN).strftime('%Y-%m-%d %H:%M:%S %Z')}] Scheduler started. Waiting for market open...")

# ---------------------------
# RUN SCHEDULER LOOP
# ---------------------------
while True:
    try:
        schedule.run_pending()
        time.sleep(60)
    except Exception as e:
        now = datetime.now(EASTERN).strftime("%Y-%m-%d %H:%M:%S %Z")
        print(f"[{now}] Scheduler loop error: {e}")
        # send_email("Scheduler Loop Error", str(e))
