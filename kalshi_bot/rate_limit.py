import asyncio
import time


class TokenBucket:
    def __init__(self, *, rate_per_s: float, burst: int) -> None:
        if rate_per_s <= 0:
            raise ValueError("rate_per_s must be > 0")
        if burst <= 0:
            raise ValueError("burst must be > 0")
        self._rate = rate_per_s
        self._capacity = float(burst)
        self._tokens = float(burst)
        self._last = time.monotonic()
        self._lock = asyncio.Lock()

    async def acquire(self, tokens: float = 1.0) -> None:
        if tokens <= 0:
            return
        async with self._lock:
            while True:
                now = time.monotonic()
                elapsed = now - self._last
                self._last = now
                self._tokens = min(self._capacity, self._tokens + elapsed * self._rate)

                if self._tokens >= tokens:
                    self._tokens -= tokens
                    return

                shortage = tokens - self._tokens
                sleep_s = shortage / self._rate
                await asyncio.sleep(max(0.001, sleep_s))

