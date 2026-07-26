/**
 * JARVIS Trading Agent - API Server
 * REST API for trading, market analysis, and portfolio management
 */

require('dotenv').config();
const express = require('express');
const cors = require('express-cors');
const helmet = require('helmet');
const compression = require('compression');
const logger = require('./server/utils/logger');

const app = express();

// Security Middleware
app.use(helmet());
app.use(compression());

// CORS Configuration
app.use(cors({
  allowedOrigins: ['*'],
  credentials: true
}));

// Body Parser
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Logging Middleware
app.use((req, res, next) => {
  logger.info(`${req.method} ${req.path}`);
  next();
});

// API Routes
app.get('/api/health', (req, res) => {
  res.json({
    status: 'ok',
    message: 'JARVIS API Server is running',
    timestamp: new Date().toISOString()
  });
});

// TODO: Add routes
// - /api/market/
// - /api/trades/
// - /api/portfolio/
// - /api/settings/

// Error Handler
app.use((err, req, res, next) => {
  logger.error(`Error: ${err.message}`, err);
  res.status(500).json({
    error: 'Internal Server Error',
    message: err.message
  });
});

// 404 Handler
app.use((req, res) => {
  res.status(404).json({
    error: 'Not Found',
    path: req.path
  });
});

const PORT = process.env.NODE_PORT || 3000;

app.listen(PORT, () => {
  logger.info(`🚀 JARVIS API Server running on port ${PORT}`);
  logger.info(`📊 Health check: http://localhost:${PORT}/api/health`);
});

module.exports = app;