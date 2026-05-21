from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, TypedDict


class MarketEvent(TypedDict):
    type: str
    ticker: str
    ts_ms: int
    payload: dict


Side = Literal["yes", "no"]
Action = Literal["buy", "sell"]


@dataclass(frozen=True)
class OrderIntent:
    ticker: str
    side: Side
    action: Action
    price_cents: int
    count: int
    client_order_id: str

