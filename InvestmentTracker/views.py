from django.shortcuts import render
from django.http import HttpResponse
from django.http import JsonResponse
import os
import requests
import json
import pandas as pd

# Stock API key is read from the environment, never hardcoded.
# Set ALPHAVANTAGE_API_KEY in your environment (or a local .env) before testing.
apikey = os.environ.get("ALPHAVANTAGE_API_KEY", "")

# CoinGecko is the crypto source — free, no API key required.
COINGECKO_BASE = "https://api.coingecko.com/api/v3"


def _cors(response):
    """Attach permissive CORS headers so the React dev server can call us."""
    response["Access-Control-Allow-Origin"] = "*"
    return response


# ---------------------------------------------------------------------------
# Crypto (CoinGecko — no key required)
# ---------------------------------------------------------------------------

def getCryptoPrice(request, coin):
    """Return the current USD price for a single coin via CoinGecko."""
    url = f"{COINGECKO_BASE}/simple/price"
    params = {
        "ids": coin,
        "vs_currencies": "usd",
        "include_24hr_change": "true",
    }
    r = requests.get(url, params=params, timeout=15)

    if r.status_code != 200:
        return _cors(JsonResponse(
            {"error": f"CoinGecko returned {r.status_code}", "coin": coin},
            status=502,
        ))

    data = r.json()
    if coin not in data:
        return _cors(JsonResponse(
            {"error": f"Unknown coin id: {coin}", "coin": coin},
            status=404,
        ))

    result = {
        "coin": coin,
        "price_usd": data[coin].get("usd"),
        "change_24h_pct": data[coin].get("usd_24h_change"),
    }
    return _cors(JsonResponse(result))


def getCryptoPriceHistory(request, coin, days):
    """Return historical daily prices (date -> usd) for a coin via CoinGecko."""
    try:
        days_int = int(days)
    except ValueError:
        days_int = 30

    url = f"{COINGECKO_BASE}/coins/{coin}/market_chart"
    params = {"vs_currency": "usd", "days": days_int}
    r = requests.get(url, params=params, timeout=20)

    if r.status_code != 200:
        return _cors(JsonResponse(
            {"error": f"CoinGecko returned {r.status_code}", "coin": coin},
            status=502,
        ))

    prices = r.json().get("prices", [])
    # CoinGecko returns [[timestamp_ms, price], ...]; convert to date -> price.
    series = {
        pd.to_datetime(ts, unit="ms").strftime("%Y-%m-%d"): price
        for ts, price in prices
    }
    return _cors(JsonResponse({"coin": coin, "days": days_int, "prices": series}))


# ---------------------------------------------------------------------------
# Stocks (AlphaVantage — requires key)
# ---------------------------------------------------------------------------

def getStockPriceHistory(request, stock, interval):
    if not apikey:
        return _cors(JsonResponse(
            {"error": "ALPHAVANTAGE_API_KEY is not set"}, status=500
        ))

    data = {
        'apikey': apikey,
        'function': 'TIME_SERIES_INTRADAY',
        'symbol': f'{stock}',
        'interval': f'{interval}',
        'outputsize': 'full'
    }
    r = requests.get("https://www.alphavantage.co/query", params=data, timeout=20)
    json_data = r.json()

    if "Time Series (15min)" not in json_data and "Time Series (60min)" not in json_data:
        # Fall back to whichever intraday key is present, or surface the error.
        time_keys = [k for k in json_data if k.startswith("Time Series (")]
        if not time_keys:
            return _cors(JsonResponse(
                {"error": "AlphaVantage did not return a time series", "raw": json_data},
                status=502,
            ))
        time_key = time_keys[0]
    else:
        time_key = "Time Series (15min)" if "Time Series (15min)" in json_data else "Time Series (60min)"

    timeseries = json_data[time_key]
    df = pd.DataFrame.from_dict(timeseries, orient='index')
    df["date"] = df.index
    df.reset_index(drop=True, inplace=True)
    result = df.to_dict(orient='index')

    return _cors(JsonResponse(result))
