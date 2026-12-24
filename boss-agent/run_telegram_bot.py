#!/usr/bin/env python
"""Start the FitCheck Telegram boss bot (owner interface).

    python run_telegram_bot.py            # long polling daemon
    python run_telegram_bot.py --once     # process pending updates and exit

The bot only drafts locally and records approval gates. It never publishes,
sends DMs or spends money.
"""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from boss_agent.telegram import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
