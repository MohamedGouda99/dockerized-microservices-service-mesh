#!/usr/bin/env python3
"""
Product Service - Microservice for product management
"""

from flask import Flask, jsonify, request
import os
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SERVICE_NAME = "product-service"
SERVICE_VERSION = os.getenv("SERVICE_VERSION", "1.0.0")
PORT = int(os.getenv("PORT", 8003))

# Mock database
products_db = {
    "1": {"id": "1", "name": "Laptop", "price": 999.99, "stock": 10},
    "2": {"id": "2", "name": "Mouse", "price": 29.99, "stock": 50},
    "3": {"id": "3", "name": "Keyboard", "price": 79.99, "stock": 30},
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

@app.route('/products', methods=['GET'])
def get_products():
    """Get all products"""
    logger.info("Getting all products")
    return jsonify(list(products_db.values())), 200

@app.route('/products/<product_id>', methods=['GET'])
def get_product(product_id):
    """Get product by ID"""
    logger.info(f"Getting product {product_id}")
    product = products_db.get(product_id)
    if product:
        return jsonify(product), 200
    return jsonify({'error': 'Product not found'}), 404

@app.route('/products', methods=['POST'])
def create_product():
    """Create a new product"""
    data = request.get_json()
    product_id = str(len(products_db) + 1)
    product = {
        'id': product_id,
        'name': data.get('name'),
        'price': data.get('price'),
        'stock': data.get('stock', 0)
    }
    products_db[product_id] = product
    logger.info(f"Created product {product_id}")
    return jsonify(product), 201

@app.route('/products/<product_id>/stock', methods=['GET'])
def get_stock(product_id):
    """Get stock level for a product"""
    product = products_db.get(product_id)
    if product:
        return jsonify({'product_id': product_id, 'stock': product['stock']}), 200
    return jsonify({'error': 'Product not found'}), 404

@app.route('/metrics')
def metrics():
    return "# HELP http_requests_total Total number of HTTP requests\n" \
           "# TYPE http_requests_total counter\n" \
           "http_requests_total 100\n", 200, {'Content-Type': 'text/plain'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=PORT, debug=False)

