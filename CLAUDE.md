# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the script

```bash
python3 weather.py
```

No dependencies beyond the Python standard library (`urllib`, `json`, `datetime`).

## Architecture

`weather.py` is a single-file script that fetches and displays weather for Saint Louis, MO (hardcoded coordinates) using the [Open-Meteo API](https://open-meteo.com/) — free, no API key required.

A single API call fetches three data types simultaneously:
- **`current`** — temperature, feels-like, humidity, wind speed/direction, weather code
- **`daily`** — high/low temps, precipitation probability, max wind speed, dominant wind direction (5 days)
- **`hourly`** — relative humidity (used to extract the noon value per day, since Open-Meteo has no daily humidity aggregate)

WMO weather codes are mapped to human-readable strings via the `WMO_CODES` dict. Wind degrees are converted to cardinal directions with `["N","NE","E","SE","S","SW","W","NW"][round(deg / 45) % 8]`.
