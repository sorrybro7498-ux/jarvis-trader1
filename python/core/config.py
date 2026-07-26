"""Configuration Management"""

import os
import yaml
import logging
from typing import Dict

logger = logging.getLogger(__name__)


def load_config() -> Dict:
    """
    Load configuration from YAML files and environment variables.
    
    Returns:
        Configuration dictionary
    """
    config = {
        'broker': {
            'type': os.getenv('BROKER_TYPE', 'oanda'),
            'api_key': os.getenv('OANDA_API_KEY'),
            'account_id': os.getenv('OANDA_ACCOUNT_ID'),
            'environment': os.getenv('OANDA_ENVIRONMENT', 'practice'),
        },
        'trading': {
            'pairs': os.getenv('TRADING_PAIRS', 'EUR/USD,GBP/USD').split(','),
            'max_position_size': float(os.getenv('MAX_POSITION_SIZE', '0.02')),
            'max_daily_loss_percent': float(os.getenv('MAX_DAILY_LOSS_PERCENT', '5')),
        },
        'strategy': {
            'name': os.getenv('STRATEGY', 'hybrid'),
            'timeframe': os.getenv('TIMEFRAME', 'H1'),
        },
        'risk': {
            'max_daily_loss_percent': float(os.getenv('MAX_DAILY_LOSS_PERCENT', '5')),
            'risk_percent': float(os.getenv('RISK_PERCENT', '2')),
            'reward_risk_ratio': float(os.getenv('REWARD_RISK_RATIO', '2')),
        },
        'indicators': {
            'rsi_period': int(os.getenv('RSI_PERIOD', '14')),
            'macd_fast': int(os.getenv('MACD_FAST', '12')),
            'macd_slow': int(os.getenv('MACD_SLOW', '26')),
        }
    }
    
    logger.info("Configuration loaded successfully")
    return config