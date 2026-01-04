# Dockerized Microservices with Service Mesh

## 🚀 Project Overview

This project demonstrates a complete microservices architecture using Docker containers, Kubernetes orchestration, and Istio service mesh. It includes multiple microservices, API gateway, distributed tracing, and comprehensive monitoring.

## 📋 Features

- **Microservices Architecture**: Multiple independent services
- **Docker Containerization**: Each service containerized
- **Kubernetes Orchestration**: Deployed on Kubernetes
- **Service Mesh (Istio)**: Traffic management, security, observability
- **API Gateway**: Kong/Traefik for API routing
- **Distributed Tracing**: Jaeger for request tracing
- **Service Discovery**: Automatic service discovery
- **Load Balancing**: Built-in load balancing
- **Circuit Breaker**: Resilience patterns

## 🏗️ Architecture

```
┌─────────────────┐
│   API Gateway   │
│   (Kong/Traefik)│
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────┐
│      Istio Service Mesh         │
├─────────────────────────────────┤
│  ┌──────────┐  ┌──────────┐    │
│  │  User    │  │  Order   │    │
│  │ Service  │  │ Service  │    │
│  └────┬─────┘  └────┬─────┘    │
│       │             │            │
│  ┌────▼─────────────▼─────┐    │
│  │    Product Service     │    │
│  └────────────────────────┘    │
└─────────────────────────────────┘
         │
         ▼
┌─────────────────┐
│   Jaeger        │
│   (Tracing)     │
└─────────────────┘
```

## 📁 Project Structure

```
.
├── services/
│   ├── user-service/
│   │   ├── Dockerfile
│   │   ├── app.py
│   │   └── requirements.txt
│   ├── order-service/
│   │   ├── Dockerfile
│   │   ├── app.py
│   │   └── requirements.txt
│   └── product-service/
│       ├── Dockerfile
│       ├── app.py
│       └── requirements.txt
├── k8s/
│   ├── namespace.yaml
│   ├── user-service/
│   │   ├── deployment.yaml
│   │   ├── service.yaml
│   │   └── virtualservice.yaml
│   ├── order-service/
│   │   ├── deployment.yaml
│   │   ├── service.yaml
│   │   └── virtualservice.yaml
│   └── product-service/
│       ├── deployment.yaml
│       ├── service.yaml
│       └── virtualservice.yaml
├── istio/
│   ├── gateway.yaml
│   ├── virtualservice.yaml
│   └── destinationrule.yaml
├── docker-compose.yml
├── scripts/
│   ├── setup.sh
│   └── deploy.sh
└── README.md
```

## 🛠️ Prerequisites

- Docker and Docker Compose
- Kubernetes cluster (minikube, kind, or cloud)
- kubectl configured
- Istio installed
- Helm 3.x (optional)

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd 4-dockerized-microservices-service-mesh
```

### 2. Install Istio

```bash
curl -L https://istio.io/downloadIstio | sh -
cd istio-*
export PATH=$PWD/bin:$PATH
istioctl install --set profile=default -y
kubectl label namespace default istio-injection=enabled
```

### 3. Build Docker Images

```bash
docker-compose build
```

Or build individually:

```bash
cd services/user-service
docker build -t user-service:latest .
```

### 4. Deploy to Kubernetes

```bash
chmod +x scripts/deploy.sh
./scripts/deploy.sh
```

Or deploy manually:

```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/user-service/
kubectl apply -f k8s/order-service/
kubectl apply -f k8s/product-service/
kubectl apply -f istio/
```

### 5. Test Locally with Docker Compose

```bash
docker-compose up -d
```

Access services:
- User Service: http://localhost:8001
- Order Service: http://localhost:8002
- Product Service: http://localhost:8003

## 📝 Configuration

### Service Configuration

Each service has its own configuration:

```python
# services/user-service/app.py
SERVICE_NAME = "user-service"
SERVICE_PORT = 8001
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://...")
```

### Istio Configuration

Traffic management in `istio/virtualservice.yaml`:

```yaml
apiVersion: networking.istio.io/v1beta1
kind: VirtualService
metadata:
  name: user-service
spec:
  hosts:
  - user-service
  http:
  - route:
    - destination:
        host: user-service
        subset: v1
      weight: 90
    - destination:
        host: user-service
        subset: v2
      weight: 10
```

## 🔒 Security Features

- **mTLS**: Mutual TLS between services
- **Authorization Policies**: Fine-grained access control
- **Network Policies**: Kubernetes network policies
- **Secrets Management**: Kubernetes secrets

## 📊 Observability

### Distributed Tracing

Jaeger traces requests across services:

```bash
kubectl port-forward -n istio-system svc/jaeger-query 16686:16686
```

Access Jaeger UI: http://localhost:16686

### Metrics

Prometheus metrics available at:
- Service metrics: `/metrics`
- Istio metrics: Available via Prometheus

### Logging

Centralized logging with Fluentd/Fluent Bit

## 🧪 Testing

### Unit Tests

```bash
cd services/user-service
python -m pytest tests/
```

### Integration Tests

```bash
docker-compose -f docker-compose.test.yml up --abort-on-container-exit
```

## 📚 Additional Resources

- [Istio Documentation](https://istio.io/docs/)
- [Kubernetes Documentation](https://kubernetes.io/docs/)
- [Docker Documentation](https://docs.docker.com/)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

MIT License

## 👤 Author

Mohamed Ashraf - DevOps Engineer

