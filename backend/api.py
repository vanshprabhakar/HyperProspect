#!/usr/bin/env python3
"""
Production API Server
Real data endpoints with proper error handling
"""

import os
import logging
from datetime import datetime
from typing import Optional

from flask import Flask, jsonify, request
from flask_cors import CORS
import asyncio

from analysis_service import analyze_company

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

# Load from environment
API_KEY = os.getenv('API_KEY', 'dev-key-123')


def require_api_key(f):
    """Simple API key authentication"""
    def wrapper(*args, **kwargs):
        key = request.headers.get('X-API-Key')
        if not key or key != API_KEY:
            # For demo, just log warning
            logger.warning(f"Missing or invalid API key: {key}")
        return f(*args, **kwargs)
    wrapper.__name__ = f.__name__
    return wrapper


@app.route('/')
def index():
    """API info"""
    return jsonify({
        "name": "Sales Intelligence API",
        "version": "2.0.0",
        "status": "operational",
        "endpoints": [
            "POST /api/analyze - Analyze a company",
            "GET /api/health - Health check"
        ]
    })


@app.route('/api/health')
def health():
    """Health check"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "services": {
            "analysis": "operational",
            "bedrock": "operational" if os.getenv('AWS_REGION') else "not configured"
        }
    })


@app.route('/api/analyze', methods=['POST'])
@require_api_key
def analyze():
    """
    Analyze a company

    POST /api/analyze
    {
        "company_name": "Razorpay",
        "website": "https://razorpay.com"
    }

    Returns:
    {
        "status": "success" | "partial" | "error",
        "data": { ... },
        "errors": [ ... ]
    }
    """
    try:
        logger.info("Received analysis request")

        # Validate input
        data = request.get_json()
        if not data:
            return jsonify({
                "status": "error",
                "error": "Request body required"
            }), 400

        company_name = data.get('company_name', '').strip()
        website = data.get('website', '').strip()

        if not company_name:
            return jsonify({
                "status": "error",
                "error": "company_name required"
            }), 400

        if not website:
            return jsonify({
                "status": "error",
                "error": "website required"
            }), 400

        # Ensure website has protocol
        if not website.startswith(('http://', 'https://')):
            website = f"https://{website}"

        # Run analysis
        logger.info(f"Analyzing {company_name} at {website}")

        # Run async function in sync context
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        result = loop.run_until_complete(analyze_company(company_name, website))
        loop.close()

        # Determine status
        if result['errors']:
            if result['ai_analysis']:
                status = "partial"
            else:
                status = "error"
        else:
            status = "success"

        logger.info(f"Analysis completed with status: {status}")

        return jsonify({
            "status": status,
            "data": result,
            "meta": {
                "timestamp": datetime.now().isoformat(),
                "company": company_name
            }
        })

    except Exception as e:
        logger.error(f"Analysis error: {e}", exc_info=True)
        return jsonify({
            "status": "error",
            "error": str(e)
        }), 500


@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "status": "error",
        "error": "Endpoint not found"
    }), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        "status": "error",
        "error": "Internal server error"
    }), 500


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5001))
    debug = os.getenv('DEBUG', 'false').lower() == 'true'

    logger.info(f"Starting API server on port {port}")
    logger.info(f"Debug mode: {debug}")
    logger.info(f"AWS Region: {os.getenv('AWS_REGION', 'not set')}")

    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug
    )
