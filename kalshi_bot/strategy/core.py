from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from kalshi_bot.config import Settings
from kalshi_bot.kalshi.types import MarketEvent, OrderIntent
from kalshi_bot.risk import RiskManager


@dataclass
class Strategy:
    settings: Settings
    risk: RiskManager

    def __post_init__(self) -> None:
        self._latest: dict[str, MarketEvent] = {}

    def on_market_event(self, event: MarketEvent) -> None:
        self._latest[event.ticker] = event

    def desired_orders(self) -> list[OrderIntent]:
        # Scaffold: No-trade by default. Plug alpha modules here once calibrated.
        return []

    def diagnostics(self) -> dict[str, Any]:
        return {"tickers": list(self._latest.keys())}

