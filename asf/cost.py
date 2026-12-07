"""Hard API budget cap, persisted across runs so restarts cannot exceed it."""
from __future__ import annotations

import json
import threading
from pathlib import Path

BUDGET_USD = 5.00
CAP_USD = 4.50


class BudgetExceeded(RuntimeError):
    pass


class CostTracker:
    def __init__(self, ledger: Path, cap: float = CAP_USD):
        self.ledger = Path(ledger)
        self.cap = cap
        self._lock = threading.Lock()
        self.spent = json.loads(self.ledger.read_text())["spent_usd"] if self.ledger.exists() else 0.0

    def check(self) -> None:
        with self._lock:
            if self.spent >= self.cap:
                raise BudgetExceeded(f"API spend ${self.spent:.4f} reached cap ${self.cap:.2f}; all API calls stopped")

    def add(self, usd: float) -> None:
        with self._lock:
            self.spent += float(usd)
            self.ledger.parent.mkdir(parents=True, exist_ok=True)
            tmp = self.ledger.with_suffix(".tmp")
            tmp.write_text(json.dumps({"spent_usd": self.spent, "cap_usd": self.cap}))
            tmp.replace(self.ledger)
