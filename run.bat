@echo off
REM ---------------------------
REM AI Trading System Setup & Run
REM ---------------------------

REM Create virtual environment
python -m venv venv

REM Activate virtual environment
call venv\Scripts\activate

REM Upgrade pip
python -m pip install --upgrade pip

REM Install dependencies
pip install -r requirements.txt

REM Run the scheduler
python main.py

pause
