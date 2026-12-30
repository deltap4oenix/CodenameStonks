# CodenameStonks

Stock/crypto tracking tool, runnable locally.

## Software Stack

- **Backend:** Python Django (local dev server)
- **Frontend:** React.js
- **Database:** none required — prices are fetched live from source APIs. (No persistence by design; a lightweight cache can be added later if rate limits warrant it.)

## Data Sources

| Asset type | Source | API key required? |
|-----------|--------|-------------------|
| Crypto | [CoinGecko](https://www.coingecko.com/) | No |
| Stocks | [AlphaVantage](https://www.alphavantage.co/) | Yes (set `ALPHAVANTAGE_API_KEY`) |

## Running locally

### Backend

```bash
# Create and activate a virtualenv, then:
pip install -r requirements.txt  # if present; else: pip install django requests pandas

# Set the stock API key (optional — only needed for stock endpoints)
export ALPHAVANTAGE_API_KEY=your_key_here

python manage.py runserver
```

### Frontend

```bash
cd codename-stonks-client
npm install
npm start
```

The React dev server runs on `http://localhost:3000` and calls the Django backend on `http://localhost:8000`.

## API Endpoints

| Endpoint | Description |
|---------|-------------|
| `GET /invest/GetCryptoPrice/<coin>` | Current USD price + 24h change for a coin (CoinGecko id, e.g. `bitcoin`) |
| `GET /invest/GetCryptoPriceHistory/<coin>/<days>` | Daily USD price history |
| `GET /invest/GetStockPriceHistory/<stock>/<interval>` | Intraday stock price history (AlphaVantage) |

> **Note:** The AlphaVantage API key must be provided via the `ALPHAVANTAGE_API_KEY` environment variable. It is no longer hardcoded in source.
