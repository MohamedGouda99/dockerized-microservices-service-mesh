#!/usr/bin/env python3
"""
User Service - Microservice for user management
"""

from flask import Flask, jsonify, request
import os
import logging
import requests

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SERVICE_NAME = "user-service"
SERVICE_VERSION = os.getenv("SERVICE_VERSION", "1.0.0")
PORT = int(os.getenv("PORT", 8001))

# Mock database
users_db = {
    "1": {"id": "1", "name": "John Doe", "email": "john@example.com"},
    "2": {"id": "2", "name": "Jane Smith", "email": "jane@example.com"},
}

@app.route('/')
def index():
    """Root endpoint"""
    return jsonify({
        'service': SERVICE_NAME,
        'version': SERVICE_VERSION,
        'status': 'running'
    })

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'}), 200

@app.route('/ready')
def ready():
    """Readiness check endpoint"""
    return jsonify({'status': 'ready'}), 200

@app.route('/users', methods=['GET'])
def get_users():
    """Get all users"""
    logger.info("Getting all users")
    return jsonify(list(users_db.values())), 200

@app.route('/users/<user_id>', methods=['GET'])
def get_user(user_id):
    """Get user by ID"""
    logger.info(f"Getting user {user_id}")
    user = users_db.get(user_id)
    if user:
        return jsonify(user), 200
    return jsonify({'error': 'User not found'}), 404

@app.route('/users', methods=['POST'])
def create_user():
    """Create a new user"""
    data = request.get_json()
    user_id = str(len(users_db) + 1)
    user = {
        'id': user_id,
        'name': data.get('name'),
        'email': data.get('email')
    }
    users_db[user_id] = user
    logger.info(f"Created user {user_id}")
    return jsonify(user), 201

@app.route('/users/<user_id>/orders', methods=['GET'])
def get_user_orders(user_id):
    """Get orders for a user (calls order service)"""
    logger.info(f"Getting orders for user {user_id}")
    order_service_url = os.getenv("ORDER_SERVICE_URL", "http://order-service:8002")
    
    try:
        response = requests.get(f"{order_service_url}/orders?user_id={user_id}", timeout=5)
        if response.status_code == 200:
            return jsonify(response.json()), 200
        return jsonify({'error': 'Failed to fetch orders'}), 500
    except Exception as e:
        logger.error(f"Error calling order service: {str(e)}")
        return jsonify({'error': 'Order service unavailable'}), 503

@app.route('/metrics')
def metrics():
    """Prometheus metrics endpoint"""
    return "# HELP http_requests_total Total number of HTTP requests\n" \
           "# TYPE http_requests_total counter\n" \
           "http_requests_total 100\n", 200, {'Content-Type': 'text/plain'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=PORT, debug=False)

