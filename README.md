# dian115 → LitePan Bridge

A personal, single-user automation script that connects MADREEL (dian115)
with a self-hosted LitePan media manager.

## What it does

- Polls the MADREEL (dian115) OpenAPI RSS subscription through the
  official Python SDK for newly shared media
- When new shares appear, sends a third-party notification webhook to
  LitePan (`POST /api/open/v1/automation/events`) so LitePan runs its
  media organization automation
- Also planned: daily check-in, share lookup, share unlock and
  share-code verification from the same script

This is a personal project for the owner's own account only. Call volume
is low (one poll every 30 minutes by default), no data is redistributed,
and no public service is offered to third parties. API keys are supplied
through environment variables and never committed to this repository.

## Configuration

| Variable | Purpose |
| --- | --- |
| `DIAN115_API_KEY` | MADREEL / dian115 OpenAPI key |
| `LITEPAN_URL` | LitePan base URL, e.g. `http://192.168.50.223:9211` |
| `LITEPAN_API_KEY` | LitePan open API key |
| `POLL_INTERVAL` | Seconds between polls (default 1800) |

## Run

```bash
python3 bridge.py
```

Requires Python 3.10+ and the official `dian115_openapi` SDK
(available after MADREEL developer approval).
