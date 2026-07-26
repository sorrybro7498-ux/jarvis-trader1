# Setup Guide

## Prerequisites

- Python 3.9+
- Node.js 16+
- Docker & Docker Compose (optional)
- Git
- API keys from OANDA or Interactive Brokers

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/sorrybro7498-ux/jarvis-trader1.git
cd jarvis-trader1
```

### 2. Setup Python Environment

```bash
cd python
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\\Scripts\\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Setup Node.js Environment

```bash
cd ../nodejs
npm install
```

### 4. Configure API Keys

```bash
# From root directory
cp .env.example .env

# Edit .env with your broker API credentials
nano .env
```

**Required credentials:**
- `OANDA_API_KEY`: Your OANDA account API key
- `OANDA_ACCOUNT_ID`: Your OANDA account ID
- `OANDA_ENVIRONMENT`: Set to `practice` for demo trading

### 5. Run Locally

**Terminal 1 - Start Python Trading Engine:**
```bash
cd python
source venv/bin/activate
python main.py
```

**Terminal 2 - Start Node.js API Server:**
```bash
cd nodejs
npm start
```

**Check Health:**
```bash
curl http://localhost:3000/api/health
```

### 6. Docker Deployment

```bash
# Build and run with Docker Compose
docker-compose up -d

# View logs
docker-compose logs -f trading-engine
docker-compose logs -f api-server

# Stop services
docker-compose down
```

## Configuration

Edit `config/trading_rules.yaml` to customize:

```yaml
trading:
  pairs:
    - EUR/USD
    - GBP/USD
  timeframe: H1

risk_management:
  max_daily_loss_percent: 5
  max_position_size: 0.02
```

## Broker Setup

### OANDA
1. Create account at https://www.oanda.com/
2. Go to Account Settings → API Access
3. Generate API token
4. Copy API Key and Account ID to `.env`
5. Use `practice` environment for demo trading

### Interactive Brokers
1. Install TWS (Trader Workstation)
2. Enable API in Settings → API → Settings
3. Update `.env` with connection details

## Testing

```bash
# Python tests
cd python
pytest tests/

# Node.js tests
cd nodejs
npm test

# Coverage reports
pytest --cov=core tests/
```

## Troubleshooting

**Issue: ModuleNotFoundError**
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

**Issue: Connection refused (API Server)**
```bash
# Check if port 3000 is in use
lsof -i :3000

# Kill process on port 3000
kill -9 <PID>
```

**Issue: OANDA authentication failed**
- Verify API key in `.env`
- Check environment is set to `practice`
- Ensure account is active

## Next Steps

1. Review [API Documentation](./api.md)
2. Explore [Strategy Documentation](./strategies.md)
3. Check [Architecture](./architecture.md)
4. Start with paper trading before live trading