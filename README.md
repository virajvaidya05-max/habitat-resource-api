# Habitat Resource API

Project consumable inventory for a closed-loop habitat over a planning horizon.

## Run

Requires Python 3.10 or newer. No external packages are needed.

```sh
python server.py
python -m unittest -v
```

Run tests before starting the server or in another terminal.

## Endpoints

- GET /health returns service status.
- POST /calculate accepts JSON and returns projected inventory and shortfall.
- Invalid inputs return HTTP 400.

Example request body

```json
{"inventory_kg": 100, "daily_use_kg": 10, "recovery_fraction": 0.8, "days": 30}
```

## Assumptions

Consumption and recovery remain constant over the horizon. The server is a localhost demonstration. The calculation lives in model.py.
