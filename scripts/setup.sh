#!/bin/bash

set -e

echo "🚀 Setting up Microservices with Service Mesh..."

# Check prerequisites
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install it first."
    exit 1
fi

if ! command -v kubectl &> /dev/null; then
    echo "❌ kubectl is not installed. Please install it first."
    exit 1
fi

# Build Docker images
echo "📦 Building Docker images..."
docker-compose build

# Load images to Kubernetes (for local clusters)
if command -v kind &> /dev/null; then
    echo "📤 Loading images to kind cluster..."
    kind load docker-image user-service:latest
    kind load docker-image order-service:latest
    kind load docker-image product-service:latest
fi

# Create namespace
echo "📦 Creating Kubernetes namespace..."
kubectl apply -f k8s/namespace.yaml

# Deploy services
echo "🚀 Deploying services..."
kubectl apply -f k8s/user-service/
kubectl apply -f k8s/order-service/
kubectl apply -f k8s/product-service/

# Deploy Istio configuration
if kubectl get namespace istio-system &> /dev/null; then
    echo "🌐 Deploying Istio configuration..."
    kubectl apply -f istio/
else
    echo "⚠️  Istio not detected. Skipping Istio configuration."
    echo "   Install Istio: https://istio.io/latest/docs/setup/getting-started/"
fi

echo "✅ Setup complete!"
echo "📊 Check status: kubectl get pods -n microservices"

