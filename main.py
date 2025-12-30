"""
main.py

Entry point for the AI trading system scheduler.
"""

from scheduler import daily_run
from datetime import datetime
import pytz

# Timezone-aware logging
EASTERN = pytz.timezone("US/Eastern")

def main() -> None:
    """
    Entry point for the AI trading system scheduler.
    """
    now = datetime.now(EASTERN).strftime("%Y-%m-%d %H:%M:%S %Z")
    print(f"[{now}] Starting AI trading system scheduler...")
    
    # Optional manual run for testing:
    # daily_run()

if __name__ == "__main__":
    main()
