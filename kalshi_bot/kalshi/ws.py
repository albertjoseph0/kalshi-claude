from __future__ import annotations

import asyncio
import json
import time
from dataclasses import dataclass
from typing import Any

import websockets

from kalshi_bot.config import Settings
from kalshi_bot.kalshi.auth import KalshiSigner
from kalshi_bot.kalshi.types import MarketEvent
from kalshi_bot.risk import KillSwitch


@dataclass
class KalshiWebSocketClient:
    settings: Settings
    killswitch: KillSwitch

    def __post_init__(self) -> None:
        self._ws: websockets.WebSocketClientProtocol | None = None
        self._queue: asyncio.Queue[MarketEvent] = asyncio.Queue(maxsize=10_000)
        self._last_msg_time = time.time()
        self._reader_task: asyncio.Task[None] | None = None
        if self.settings.private_key_pem:
            self._signer = KalshiSigner.from_pem(api_key_id=self.settings.api_key_id, pem=self.settings.private_key_pem)
        else:
            assert self.settings.private_key_path is not None
            self._signer = KalshiSigner.from_path(api_key_id=self.settings.api_key_id, path=self.settings.private_key_path)

    async def __aenter__(self) -> "KalshiWebSocketClient":
        # WebSocket auth is signature-header based (endpoint path depends on WS URL).
        from urllib.parse import urlparse

        parsed = urlparse(self.settings.ws_url)
        headers = self._signer.sign(method="GET", path=parsed.path, body="")
        # websockets version compat: `additional_headers` (new) vs `extra_headers` (old).
        try:
            self._ws = await websockets.connect(
                self.settings.ws_url, ping_interval=20, ping_timeout=20, additional_headers=headers
            )
        except TypeError:
            self._ws = await websockets.connect(self.settings.ws_url, ping_interval=20, ping_timeout=20, extra_headers=headers)
        self._reader_task = asyncio.create_task(self._reader())
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        if self._reader_task is not None:
            self._reader_task.cancel()
            try:
                await self._reader_task
            except asyncio.CancelledError:
                pass
            self._reader_task = None

        if self._ws is not None:
            await self._ws.close()
            self._ws = None

    async def subscribe_orderbooks(self, tickers: list[str]) -> None:
        assert self._ws is not None
        msg = {
            "type": "subscribe",
            "channels": ["orderbook_delta"],
        }
        if self.settings.ws_use_sids:
            msg["sids"] = tickers
        else:
            msg["tickers"] = tickers
        await self._ws.send(json.dumps(msg))

    async def _reader(self) -> None:
        assert self._ws is not None
        while True:
            raw = await self._ws.recv()
            self._last_msg_time = time.time()

            try:
                data = json.loads(raw)
            except json.JSONDecodeError:
                continue

            event_type = str(data.get("type", "unknown"))
            ticker = str(data.get("ticker", ""))
            ts_ms = int(data.get("ts_ms", time.time() * 1000))
            payload = dict(data)

            if not ticker:
                continue

            event: MarketEvent = {"type": event_type, "ticker": ticker, "ts_ms": ts_ms, "payload": payload}
            try:
                self._queue.put_nowait(event)
            except asyncio.QueueFull:
                self.killswitch.trip("ws_queue_overflow")

    async def next_event(self, *, timeout_s: float) -> MarketEvent | None:
        try:
            return await asyncio.wait_for(self._queue.get(), timeout=timeout_s)
        except asyncio.TimeoutError:
            return None

    def last_message_time(self) -> float:
        return self._last_msg_time
