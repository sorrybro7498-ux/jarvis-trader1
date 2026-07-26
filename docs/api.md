# API Documentation

## Base URL

```
http://localhost:3000/api
```

## Endpoints

### Health Check

```http
GET /health
```

Check if API server is running.

**Response:**
```json
{
  "status": "ok",
  "message": "JARVIS API Server is running",
  "timestamp": "2024-01-01T12:00:00Z"
}
```

### Market Data

#### Get Current Price

```http
GET /market/price/:pair
```

**Parameters:**
- `pair`: Currency pair (e.g., EUR/USD)

**Response:**
```json
{
  "pair": "EUR/USD",
  "bid": 1.0950,
  "ask": 1.0952,
  "timestamp": "2024-01-01T12:00:00Z"
}
```

#### Get Market Analysis

```http
GET /market/analysis/:pair
```

**Parameters:**
- `pair`: Currency pair (e.g., EUR/USD)

**Response:**
```json
{
  "pair": "EUR/USD",
  "price": 1.0951,
  "signal": "BUY",
  "strength": 0.75,
  "indicators": {
    "rsi": 35,
    "macd": "BULLISH",
    "trend": "UP"
  },
  "timestamp": "2024-01-01T12:00:00Z"
}
```

### Trades

#### Get Open Trades

```http
GET /trades
```

**Response:**
```json
{
  "trades": [
    {
      "id": "trade-123",
      "pair": "EUR/USD",
      "type": "BUY",
      "entry_price": 1.0950,
      "stop_loss": 1.0900,
      "take_profit": 1.1050,
      "opened_at": "2024-01-01T11:00:00Z"
    }
  ]
}
```

#### Open New Trade

```http
POST /trades
```

**Body:**
```json
{
  "pair": "EUR/USD",
  "type": "BUY",
  "units": 10000,
  "stop_loss": 1.0900,
  "take_profit": 1.1050
}
```

#### Close Trade

```http
DELETE /trades/:id
```

**Response:**
```json
{
  "id": "trade-123",
  "status": "closed",
  "exit_price": 1.1000,
  "profit_loss": 50,
  "closed_at": "2024-01-01T12:30:00Z"
}
```

### Portfolio

#### Get Portfolio Summary

```http
GET /portfolio
```

**Response:**
```json
{
  "account_balance": 100000,
  "available_balance": 95000,
  "open_trades": 1,
  "total_profit_loss": 500,
  "daily_loss": 200,
  "max_drawdown": 2.5,
  "win_rate": 65.5,
  "timestamp": "2024-01-01T12:00:00Z"
}
```

### Settings

#### Get Agent Settings

```http
GET /settings
```

#### Update Agent Settings

```http
PUT /settings
```

**Body:**
```json
{
  "max_daily_loss_percent": 5,
  "risk_percent_per_trade": 2,
  "trading_enabled": true
}
```

## Error Responses

**400 Bad Request:**
```json
{
  "error": "Bad Request",
  "message": "Invalid parameters"
}
```

**401 Unauthorized:**
```json
{
  "error": "Unauthorized",
  "message": "Invalid API key"
}
```

**404 Not Found:**
```json
{
  "error": "Not Found",
  "message": "Resource not found"
}
```

**500 Internal Server Error:**
```json
{
  "error": "Internal Server Error",
  "message": "Something went wrong"
}
```