import os
import json
from datetime import date
from typing import Optional

import alpaca_trade_api as tradeapi

from config import (
    ALPACA_API_KEY,
    ALPACA_SECRET_KEY,
    BASE_URL,
    TICKERS,
    STOP_LOSS_PERCENT,
    POSITION_SIZE_PERCENT,
    MAX_DAILY_LOSS
)
from model import load_model
from data_fetcher import fetch_market_data
from utils import send_email  # Your type-safe email utility

# ---------------------------
# Alpaca Connection
# ---------------------------
api = tradeapi.REST(
    ALPACA_API_KEY,
    ALPACA_SECRET_KEY,
    BASE_URL,
    api_version="v2"
)

P_L_FILE = "daily_pl.json"

# ---------------------------
# DAILY P&L TRACKING
# ---------------------------

def get_daily_pl() -> float:
    today = str(date.today())
    if os.path.exists(P_L_FILE):
        with open(P_L_FILE, "r") as f:
            data = json.load(f)
            if data.get("date") == today:
                return float(data.get("pl", 0.0))
    return 0.0

def update_daily_pl(delta: float) -> None:
    today = str(date.today())
    pl = get_daily_pl() + delta
    with open(P_L_FILE, "w") as f:
        json.dump({"date": today, "pl": pl}, f)

def max_loss_reached() -> bool:
    return get_daily_pl() <= -MAX_DAILY_LOSS

# ---------------------------
# MAIN TRADING LOGIC
# ---------------------------

def trade_ticker(ticker: str) -> None:
    """Execute one paper trade for a given ticker with risk management and notifications."""
    if max_loss_reached():
        msg = "Max daily loss reached — trading halted."
        print(msg)
        send_email("Trading Halted", msg)
        return

    df = fetch_market_data(ticker).iloc[-1:]
    model = load_model(ticker)

    signal = int(model.predict(df[["MA_short", "MA_long"]])[0])
    price = df["Adj Close"].values[0] if "Adj Close" in df.columns else df["Close"].values[0]

    account = api.get_account()
    cash = float(account.cash)

    # Fetch current position
    try:
        position = api.get_position(ticker)
        qty_held = int(position.qty)
        avg_price = float(position.avg_entry_price)
    except tradeapi.rest.APIError:
        qty_held = 0
        avg_price = 0.0

    # ---------------------------
    # STOP LOSS
    # ---------------------------
    if qty_held > 0 and price < avg_price * (1 - STOP_LOSS_PERCENT):
        try:
            api.submit_order(
                symbol=ticker,
                qty=qty_held,
                side="sell",
                type="market",
                time_in_force="gtc"
            )
            loss = (price - avg_price) * qty_held
            update_daily_pl(loss)
            msg = f"STOP LOSS: Sold {qty_held} {ticker} @ {price}"
            print(msg)
            send_email("Stop Loss Triggered", msg)
        except Exception as e:
            print(f"STOP LOSS failed: {e}")
        return

    # ---------------------------
    # POSITION SIZING
    # ---------------------------
    trade_cash = cash * POSITION_SIZE_PERCENT
    qty_to_buy = int(trade_cash / price)

    # ---------------------------
    # TRADE DECISIONS
    # ---------------------------
    try:
        if signal == 1 and qty_to_buy > 0:
            api.submit_order(
                symbol=ticker,
                qty=qty_to_buy,
                side="buy",
                type="market",
                time_in_force="gtc"
            )
            msg = f"BUY: {qty_to_buy} {ticker} @ {price}"
            print(msg)
            send_email("Trade Executed", msg)

        elif signal == -1 and qty_held > 0:
            api.submit_order(
                symbol=ticker,
                qty=qty_held,
                side="sell",
                type="market",
                time_in_force="gtc"
            )
            profit = (price - avg_price) * qty_held
            update_daily_pl(profit)
            msg = f"SELL: {qty_held} {ticker} @ {price}"
            print(msg)
            send_email("Trade Executed", msg)

        else:
            print(f"HOLD: {ticker}")

    except Exception as e:
        print(f"Trade execution failed for {ticker}: {e}")
        send_email("Trade Execution Failed", f"{ticker}: {e}")

# ---------------------------
# MULTI-TICKER ENTRY POINT
# ---------------------------

def paper_trade_all() -> None:
    """Run paper trades for all tickers defined in config.TICKERS"""
    for ticker in TICKERS:
        trade_ticker(ticker)
