from __future__ import annotations

import json
import time
from dataclasses import dataclass
from typing import Any
from uuid import uuid4

import httpx

from kalshi_bot.config import Settings
from kalshi_bot.kalshi.auth import KalshiSigner
from kalshi_bot.kalshi.types import OrderIntent
from kalshi_bot.rate_limit import TokenBucket
from kalshi_bot.risk import KillSwitch


@dataclass
class KalshiRestClient:
    settings: Settings
    killswitch: KillSwitch

    def __post_init__(self) -> None:
        if self.settings.private_key_pem:
            self._signer = KalshiSigner.from_pem(api_key_id=self.settings.api_key_id, pem=self.settings.private_key_pem)
        else:
            assert self.settings.private_key_path is not None
            self._signer = KalshiSigner.from_path(api_key_id=self.settings.api_key_id, path=self.settings.private_key_path)

        self._http: httpx.AsyncClient | None = None
        self._bucket = TokenBucket(rate_per_s=self.settings.rest_rps, burst=self.settings.rest_burst)
        self._open_orders: dict[str, dict[str, Any]] = {}
        self._last_requote_ms: dict[str, int] = {}

    async def __aenter__(self) -> "KalshiRestClient":
        self._http = httpx.AsyncClient(base_url=self.settings.base_url, timeout=10.0)
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        if self._http is not None:
            await self._http.aclose()
            self._http = None

    async def _request(self, method: str, path: str, *, json_body: Any | None = None) -> Any:
        self.killswitch.raise_if_tripped()
        assert self._http is not None

        body = "" if json_body is None else json.dumps(json_body, separators=(",", ":"), sort_keys=True)
        headers = self._signer.sign(method=method, path=path, body=body)
        await self._bucket.acquire()

        resp = await self._http.request(method, path, headers=headers, content=body if body else None)
        if resp.status_code == 429:
            self.killswitch.trip("rest_rate_limited")
        resp.raise_for_status()
        if resp.headers.get("content-type", "").startswith("application/json"):
            return resp.json()
        return resp.text

    async def get_positions(self) -> Any:
        return await self._request("GET", "/portfolio/positions")

    async def list_orders(self) -> Any:
        return await self._request("GET", "/portfolio/orders")

    async def create_order(self, intent: OrderIntent) -> Any:
        if not self.settings.trading_enabled or self.settings.dry_run:
            return {"dry_run": True, "intent": intent}

        payload: dict[str, Any] = {
            "ticker": intent.ticker,
            "side": intent.side,
            "action": intent.action,
            "count": intent.count,
            "client_order_id": intent.client_order_id,
        }
        if intent.side == "yes":
            payload["yes_price"] = intent.price_cents
        else:
            payload["no_price"] = intent.price_cents
        return await self._request("POST", "/portfolio/orders", json_body=payload)

    async def cancel_order(self, order_id: str) -> Any:
        if not self.settings.trading_enabled or self.settings.dry_run:
            return {"dry_run": True, "order_id": order_id}

        # Cancel semantics vary across API versions; keep contained here to adjust after freezing the spec.
        try:
            return await self._request("DELETE", f"/portfolio/orders/{order_id}")
        except httpx.HTTPStatusError:
            return await self._request("POST", f"/portfolio/orders/{order_id}/cancel")

    async def sync_orders(self, *, desired_orders: list[OrderIntent]) -> None:
        # Scaffold: simple throttled create-only loop. Expand to full diff/cancel-replace after API contract freeze.
        now_ms = int(time.time() * 1000)
        for intent in desired_orders:
            last = self._last_requote_ms.get(intent.ticker, 0)
            if now_ms - last < self.settings.requote_min_interval_ms:
                continue
            self._last_requote_ms[intent.ticker] = now_ms

            if not intent.client_order_id:
                intent = OrderIntent(
                    ticker=intent.ticker,
                    side=intent.side,
                    action=intent.action,
                    price_cents=intent.price_cents,
                    count=intent.count,
                    client_order_id=str(uuid4()),
                )
            await self.create_order(intent)

