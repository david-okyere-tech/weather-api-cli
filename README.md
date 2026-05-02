# Weather API CLI

A simple Python command-line tool that fetches real-time weather data using the Open-Meteo API.

## What It Does
- Takes a city name as user input
- Fetches current temperature, "feels like" temperature, conditions, and humidity
- Handles errors gracefully (invalid cities, network timeouts, API failures)

## Tech Stack
- Python 3
- `requests` library
- Open-Meteo API (no key required)

## How to Run
1. Clone the repo
2. Install dependencies: `pip install requests`
3. Run: `python weather.py`

## Why I Built This
I wanted hands-on experience with REST APIs, JSON parsing, HTTP status codes, and error handling — skills that translate directly to troubleshooting SaaS integrations and technical support.
