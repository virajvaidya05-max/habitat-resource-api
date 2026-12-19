# Habitat Resource API

Project consumable inventory over a planning horizon with a constant recovery fraction.

## How the service works

1. `server.py` receives HTTP requests. GET `/health` returns `{"status":"ok"}`. POST `/calculate` reads a JSON object and calls `calculate` from `model.py`.
2. The model reads required fields and uses `validation.number` to check numeric inputs. Values must be finite and meet the minimum. Booleans are rejected.
3. The handler returns the result as JSON. Invalid input, missing fields or malformed JSON return HTTP 400 with an `error` field. Unknown paths return HTTP 404. The request body must be 1–65,536 bytes.

## Files

| File | Purpose |
| --- | --- |
| `server.py` | Runs the local HTTP server and handles routes and JSON responses. |
| `model.py` | Contains the calculation independently of HTTP. |
| `validation.py` | Checks numeric types, finiteness and lower bounds. |
| `test_model.py` | Exercises the calculation using Python's unittest module. |

## Run locally

Use Python 3.10 or newer. No external packages are required.

```sh
python -m unittest -v
python server.py
```

The server listens at `http://127.0.0.1:8000`. Run requests in another terminal. Stop the server with Ctrl+C. Each project uses the same port, so run one at a time unless you change the port in `server.py`.

## Calculation

The model computes `net_daily_use_kg = daily_use_kg × (1 − recovery_fraction)`. It subtracts net daily use multiplied by days from the starting inventory. A positive balance becomes remaining inventory. A negative balance becomes a shortfall.

| Input | Meaning |
| --- | --- |
| `inventory_kg` | Starting inventory in kilograms. |
| `daily_use_kg` | Gross daily use in kilograms. |
| `recovery_fraction` | Fraction recovered, from 0 through 1. |
| `days` | Planning horizon in days. |

All inputs must be nonnegative. The response contains `net_daily_use_kg`, `remaining_kg` and `shortfall_kg`, each rounded to four decimals. Remaining inventory and shortfall are clamped to zero when their respective values would be negative.

## Worked example

```json
{"inventory_kg": 100, "daily_use_kg": 10, "recovery_fraction": 0.8, "days": 30}
```

Recovery leaves 10 × (1 − 0.8) = 2 kg of net use per day. Over 30 days this consumes 60 kg, leaving 40 kg.

```json
{"net_daily_use_kg": 2, "remaining_kg": 40, "shortfall_kg": 0}
```

The projection assumes constant consumption and recovery. It does not model resupply or changes in daily demand.

## Tests

`test_projection` checks the 40 kg remaining in the example. `test_invalid_recovery` checks that a recovery fraction above 1 raises a ValueError.
