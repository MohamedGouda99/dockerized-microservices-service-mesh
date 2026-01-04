#!/usr/bin/env python3
"""
Order Service - Microservice for order management
"""

from flask import Flask, jsonify, request
import os
import logging
import requests

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SERVICE_NAME = "order-service"
SERVICE_VERSION = os.getenv("SERVICE_VERSION", "1.0.0")
PORT = int(os.getenv("PORT", 8002))

# Mock database
orders_db = {
    "1": {"id": "1", "user_id": "1", "product_id": "1", "quantity": 2, "status": "pending"},
    "2": {"id": "2", "user_id": "1", "product_id": "2", "quantity": 1, "status": "completed"},
}

@app.route('/')
def index():
    return jsonify({
        'service': SERVICE_NAME,
        'version': SERVICE_VERSION,
        'status': 'running'
    })

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'}), 200

@app.route('/ready')
def ready():
    return jsonify({'status': 'ready'}), 200

@app.route('/orders', methods=['GET'])
def get_orders():
    """Get all orders or filter by user_id"""
    user_id = request.args.get('user_id')
    logger.info(f"Getting orders for user_id={user_id}")
    
    if user_id:
        filtered_orders = [o for o in orders_db.values() if o['user_id'] == user_id]
        return jsonify(filtered_orders), 200
    
    return jsonify(list(orders_db.values())), 200

@app.route('/orders/<order_id>', methods=['GET'])
def get_order(order_id):
    """Get order by ID"""
    logger.info(f"Getting order {order_id}")
    order = orders_db.get(order_id)
    if order:
        return jsonify(order), 200
    return jsonify({'error': 'Order not found'}), 404

@app.route('/orders', methods=['POST'])
def create_order():
    """Create a new order"""
    data = request.get_json()
    order_id = str(len(orders_db) + 1)
    order = {
        'id': order_id,
        'user_id': data.get('user_id'),
        'product_id': data.get('product_id'),
        'quantity': data.get('quantity', 1),
        'status': 'pending'
    }
    orders_db[order_id] = order
    logger.info(f"Created order {order_id}")
    return jsonify(order), 201

@app.route('/orders/<order_id>/product', methods=['GET'])
def get_order_product(order_id):
    """Get product details for an order (calls product service)"""
    logger.info(f"Getting product for order {order_id}")
    order = orders_db.get(order_id)
    if not order:
        return jsonify({'error': 'Order not found'}), 404
    
    product_service_url = os.getenv("PRODUCT_SERVICE_URL", "http://product-service:8003")
    
    try:
        response = requests.get(f"{product_service_url}/products/{order['product_id']}", timeout=5)
        if response.status_code == 200:
            return jsonify(response.json()), 200
        return jsonify({'error': 'Failed to fetch product'}), 500
    except Exception as e:
        logger.error(f"Error calling product service: {str(e)}")
        return jsonify({'error': 'Product service unavailable'}), 503

@app.route('/metrics')
def metrics():
    return "# HELP http_requests_total Total number of HTTP requests\n" \
           "# TYPE http_requests_total counter\n" \
           "http_requests_total 100\n", 200, {'Content-Type': 'text/plain'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=PORT, debug=False)

