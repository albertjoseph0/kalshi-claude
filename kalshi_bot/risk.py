from __future__ import annotations

import time
from dataclasses import dataclass

from kalshi_bot.config import Settings


class KillSwitch(Exception):
    def __init__(self, *, settings: Settings) -> None:
        super().__init__("Kill switch tripped")
        self._settings = settings
        self._reason: str | None = None
        self._ts: float | None = None

    def trip(self, reason: str) -> None:
        if self._reason is None:
            self._reason = reason
            self._ts = time.time()

    def raise_if_tripped(self) -> None:
        if self._reason is not None:
            raise RuntimeError(f"Kill switch tripped: {self._reason}")

    @property
    def reason(self) -> str | None:
        return self._reason


@dataclass
class RiskManager:
    settings: Settings
    realized_pnl_cents: int = 0

    def record_fill_pnl(self, pnl_cents: int) -> None:
        self.realized_pnl_cents += pnl_cents

    def raise_if_daily_loss_exceeded(self) -> None:
        if -self.realized_pnl_cents >= self.settings.max_daily_loss_cents:
            raise RuntimeError("Daily loss limit exceeded")

