# kalshi-bot (scaffold)

This repository contains research notes plus a minimal Python scaffold for a Kalshi CLOB trading bot (REST + WebSocket + risk gates + strategy hooks).

## Quickstart

1) Create your local environment file:

- Copy `.env.example` to `.env`
- Fill in the required values

2) Install and run:

```bash
python -m pip install -e .
kalshi-bot --help
```

## Safety

Trading is **disabled by default**. To enable live order placement, set:

- `TRADING_ENABLED=true`

You should start in demo/sandbox and only increase size after validating:

- request throttling behavior
- order idempotency (`client_order_id`)
- portfolio reconciliation vs fills/orders
- kill switches

