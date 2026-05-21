import asyncio
import time

from kalshi_bot.config import Settings
from kalshi_bot.kalshi.rest import KalshiRestClient
from kalshi_bot.kalshi.ws import KalshiWebSocketClient
from kalshi_bot.risk import KillSwitch, RiskManager
from kalshi_bot.strategy.core import Strategy


class BotEngine:
    def __init__(self, *, settings: Settings, tickers: list[str]) -> None:
        self._settings = settings
        self._tickers = tickers
        self._killswitch = KillSwitch(settings=settings)
        self._risk = RiskManager(settings=settings)
        self._rest = KalshiRestClient(settings=settings, killswitch=self._killswitch)
        self._strategy = Strategy(settings=settings, risk=self._risk)
        self._ws = KalshiWebSocketClient(settings=settings, killswitch=self._killswitch)

    async def run(self) -> None:
        start = time.time()
        async with self._rest, self._ws:
            await self._ws.subscribe_orderbooks(self._tickers)

            while True:
                self._killswitch.raise_if_tripped()
                self._risk.raise_if_daily_loss_exceeded()

                update = await self._ws.next_event(timeout_s=5.0)
                if update is None:
                    if time.time() - self._ws.last_message_time() > self._settings.ws_disconnect_kill_seconds:
                        self._killswitch.trip("ws_disconnected")
                    continue

                self._strategy.on_market_event(update)
                desired = self._strategy.desired_orders()
                await self._rest.sync_orders(desired_orders=desired)

                if time.time() - start > 60 * 60 * 24:
                    self._killswitch.trip("max_runtime")

