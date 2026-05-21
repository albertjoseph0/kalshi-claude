from __future__ import annotations

from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any

from dotenv import load_dotenv


def _env_bool(value: str | None, *, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "t", "yes", "y", "on"}


def _env_int(value: str | None, *, default: int) -> int:
    if value is None or value.strip() == "":
        return default
    return int(value)


def _env_float(value: str | None, *, default: float) -> float:
    if value is None or value.strip() == "":
        return default
    return float(value)


@dataclass(frozen=True)
class Settings:
    env: str
    base_url: str
    ws_url: str

    api_key_id: str
    private_key_path: Path | None
    private_key_pem: str | None

    trading_enabled: bool
    dry_run: bool

    rest_rps: float
    rest_burst: int
    max_cancels_per_minute: int
    requote_min_interval_ms: int

    ws_disconnect_kill_seconds: int
    max_daily_loss_cents: int
    ws_use_sids: bool

    @staticmethod
    def load(*, validate: bool = True) -> "Settings":
        load_dotenv(override=False)
        import os

        env = os.environ.get("KALSHI_ENV", "demo").strip().lower()

        base_url = os.environ.get("KALSHI_BASE_URL", "").strip()
        ws_url = os.environ.get("KALSHI_WS_URL", "").strip()
        if not base_url:
            base_url = "https://trading-api.kalshi.com/v1" if env == "prod" else "https://demo.kalshi.com/trade-api/v2"
        if not ws_url:
            ws_url = (
                "wss://external-api-ws.kalshi.com/trade-api/ws/v2"
                if env == "prod"
                else "wss://external-api-ws.demo.kalshi.co/trade-api/ws/v2"
            )

        api_key_id = os.environ.get("KALSHI_API_KEY_ID", "").strip()
        private_key_path = os.environ.get("KALSHI_PRIVATE_KEY_PATH", "").strip()
        private_key_pem = os.environ.get("KALSHI_PRIVATE_KEY_PEM", "").strip()

        settings = Settings(
            env=env,
            base_url=base_url,
            ws_url=ws_url,
            api_key_id=api_key_id,
            private_key_path=Path(private_key_path) if private_key_path else None,
            private_key_pem=private_key_pem or None,
            trading_enabled=_env_bool(os.environ.get("TRADING_ENABLED"), default=False),
            dry_run=_env_bool(os.environ.get("DRY_RUN"), default=True),
            rest_rps=_env_float(os.environ.get("REST_RPS"), default=10.0),
            rest_burst=_env_int(os.environ.get("REST_BURST"), default=20),
            max_cancels_per_minute=_env_int(os.environ.get("MAX_CANCELS_PER_MINUTE"), default=120),
            requote_min_interval_ms=_env_int(os.environ.get("REQUOTE_MIN_INTERVAL_MS"), default=250),
            ws_disconnect_kill_seconds=_env_int(os.environ.get("WS_DISCONNECT_KILL_SECONDS"), default=15),
            max_daily_loss_cents=_env_int(os.environ.get("MAX_DAILY_LOSS_CENTS"), default=5000),
            ws_use_sids=_env_bool(os.environ.get("WS_USE_SIDS"), default=False),
        )
        if validate:
            settings._validate()
        return settings

    def redacted(self) -> "Settings":
        return replace(
            self,
            api_key_id="***" if self.api_key_id else "",
            private_key_path=Path("***") if self.private_key_path else None,
            private_key_pem="***" if self.private_key_pem else None,
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "env": self.env,
            "base_url": self.base_url,
            "ws_url": self.ws_url,
            "api_key_id": self.api_key_id,
            "private_key_path": str(self.private_key_path) if self.private_key_path else None,
            "private_key_pem": self.private_key_pem,
            "trading_enabled": self.trading_enabled,
            "dry_run": self.dry_run,
            "rest_rps": self.rest_rps,
            "rest_burst": self.rest_burst,
            "max_cancels_per_minute": self.max_cancels_per_minute,
            "requote_min_interval_ms": self.requote_min_interval_ms,
            "ws_disconnect_kill_seconds": self.ws_disconnect_kill_seconds,
            "max_daily_loss_cents": self.max_daily_loss_cents,
            "ws_use_sids": self.ws_use_sids,
        }

    def _validate(self) -> None:
        if self.env not in {"demo", "prod"}:
            raise ValueError("KALSHI_ENV must be 'demo' or 'prod'")

        if not self.api_key_id:
            raise ValueError("KALSHI_API_KEY_ID is required")

        if bool(self.private_key_path) == bool(self.private_key_pem):
            raise ValueError("Provide exactly one of KALSHI_PRIVATE_KEY_PATH or KALSHI_PRIVATE_KEY_PEM")

        if self.private_key_path and not self.private_key_path.exists():
            raise ValueError(f"KALSHI_PRIVATE_KEY_PATH does not exist: {self.private_key_path}")

        if self.trading_enabled and self.dry_run:
            raise ValueError("Invalid config: TRADING_ENABLED=true requires DRY_RUN=false")
