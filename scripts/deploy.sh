#!/bin/bash

set -e

echo "🚀 Deploying microservices to Kubernetes..."

# Build images
echo "📦 Building Docker images..."
docker-compose build

# Apply Kubernetes manifests
echo "📦 Applying Kubernetes manifests..."
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/user-service/
kubectl apply -f k8s/order-service/
kubectl apply -f k8s/product-service/

# Apply Istio configuration if available
if kubectl get namespace istio-system &> /dev/null; then
    echo "🌐 Applying Istio configuration..."
    kubectl apply -f istio/
fi

# Wait for deployments
echo "⏳ Waiting for deployments to be ready..."
kubectl wait --for=condition=available --timeout=300s deployment/user-service -n microservices
kubectl wait --for=condition=available --timeout=300s deployment/order-service -n microservices
kubectl wait --for=condition=available --timeout=300s deployment/product-service -n microservices

echo "✅ Deployment complete!"
echo "📊 Check status: kubectl get pods -n microservices"

