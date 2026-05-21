from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass
class Expert:
    name: str

    def prob(self, *, ticker: str, ts_ms: int) -> float:
        raise NotImplementedError


@dataclass
class WeightedMajority:
    experts: list[Expert]
    eta: float = 0.05

    def __post_init__(self) -> None:
        if not self.experts:
            raise ValueError("experts must be non-empty")
        self._weights = {e.name: 1.0 for e in self.experts}
        self._last_price: dict[str, float] = {}
        self._last_ts_ms: dict[str, int] = {}

    def predict(self, *, ticker: str, ts_ms: int) -> float:
        probs = []
        weights = []
        for expert in self.experts:
            p = float(expert.prob(ticker=ticker, ts_ms=ts_ms))
            p = min(0.999, max(0.001, p))
            probs.append(p)
            weights.append(self._weights[expert.name])
        denom = sum(weights)
        return sum(w * p for w, p in zip(weights, probs, strict=True)) / denom

    def update_from_price_move(self, *, ticker: str, ts_ms: int, market_price: float) -> None:
        last = self._last_price.get(ticker)
        last_ts = self._last_ts_ms.get(ticker)
        self._last_price[ticker] = market_price
        self._last_ts_ms[ticker] = ts_ms

        if last is None or last_ts is None or ts_ms <= last_ts:
            return

        dp = market_price - last
        for expert in self.experts:
            p = float(expert.prob(ticker=ticker, ts_ms=last_ts))
            # One-step “trading score” proxy: position ∝ (p - last_price), P&L ∝ position * dp
            position = p - last
            pnl = position * dp
            self._weights[expert.name] *= math.exp(self.eta * pnl)

        # Renormalize to prevent blowups
        total = sum(self._weights.values())
        if total <= 0:
            for k in self._weights:
                self._weights[k] = 1.0
            return
        for k in self._weights:
            self._weights[k] /= total

