#!/usr/bin/env python3
"""
JARVIS Trading Agent - Main Entry Point

An AI-powered Forex trading bot that analyzes live markets
and executes professional trades autonomously.
"""

import os
import sys
import logging
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
load_dotenv()

# Setup logging
from core.utils.logger import setup_logger
logger = setup_logger(__name__)

# Import core modules
from core.agent import JARVISAgent
from core.config import load_config


def main():
    """
    Main entry point for JARVIS trading agent.
    """
    try:
        logger.info("🤖 JARVIS Trading Agent Starting...")
        
        # Load configuration
        config = load_config()
        logger.info(f"Configuration loaded: {config['trading']['pairs']}")
        
        # Initialize JARVIS Agent
        agent = JARVISAgent(config)
        logger.info("JARVIS Agent initialized successfully")
        
        # Start the agent
        logger.info("Starting market analysis and trading...")
        agent.run()
        
    except KeyboardInterrupt:
        logger.info("\n🛑 JARVIS Agent stopped by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"❌ Fatal error: {str(e)}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()