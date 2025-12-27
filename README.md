# 🔬 MLOps Experiment Tracker

> Production-grade experiment tracking and model deployment platform with MLflow, PostgreSQL, and comprehensive monitoring

[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-green.svg)](https://fastapi.tiangolo.com/)
[![MLflow](https://img.shields.io/badge/MLflow-2.10.0-blue.svg)](https://mlflow.org/)
[![Docker](https://img.shields.io/badge/docker-ready-blue.svg)](https://www.docker.com/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

## 📋 Overview

A complete MLOps platform for tracking machine learning experiments, managing model lifecycle, and monitoring production deployments. Built with industry-standard tools and designed for enterprise-scale ML operations.

### ✨ Key Features

- **📊 Experiment Tracking**: Log parameters, metrics, and artifacts with MLflow
- **🗄️ Model Registry**: Version control and lifecycle management for ML models
- **📈 Performance Monitoring**: Real-time metrics with Prometheus and Grafana
- **🔌 REST API**: FastAPI-based API for seamless integration
- **💾 Persistent Storage**: PostgreSQL backend for reliable metadata storage
- **🎨 Modern UI**: Streamlit interface + MLflow native UI
- **🐳 Docker Ready**: Complete containerized deployment
- **🔒 Production Ready**: Health checks, logging, and error handling

## 🎥 Demo

![MLOps Tracker Demo](docs/demo.gif)

### Dashboard Views
- Experiment comparison and visualization
- Model performance metrics
- System health monitoring
- Deployment pipeline status

## 🏗️ Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  Streamlit  │────▶│   FastAPI   │────▶│   MLflow    │
│  Frontend   │     │   Backend   │     │   Server    │
└─────────────┘     └─────────────┘     └─────────────┘
                           │                    │
                           │                    │
                           ▼                    ▼
                    ┌─────────────┐     ┌─────────────┐
                    │ Prometheus  │     │ PostgreSQL  │
                    │ Monitoring  │     │  Metadata   │
                    └─────────────┘     └─────────────┘
                           │
                           ▼
                    ┌─────────────┐
                    │   Grafana   │
                    │ Dashboards  │
                    └─────────────┘
```

### Technology Stack

**Core Components:**
- **MLflow**: Experiment tracking and model registry
- **FastAPI**: High-performance REST API
- **PostgreSQL**: Reliable metadata storage
- **Prometheus**: Metrics collection and monitoring
- **Grafana**: Visualization and alerting

**Additional Tools:**
- **Streamlit**: User-friendly web interface
- **Docker**: Containerization and orchestration
- **Python 3.10+**: Core development language

## 🚀 Quick Start

### Prerequisites

- Docker Desktop (4GB+ RAM recommended)
- 5GB+ disk space
- Internet connection (for pulling images)

### One-Command Deployment

```bash
# Clone the repository
git clone https://github.com/Rahulrajtiwari/mlops-experiment-tracker.git
cd mlops-experiment-tracker

# Start all services
docker-compose up -d

# Wait for services to be healthy (~1 minute)
docker-compose ps

# Access the applications
```

### Access URLs

| Service | URL | Description |
|---------|-----|-------------|
| 🎨 Streamlit UI | http://localhost:8503 | User-friendly interface |
| 🚀 FastAPI Backend | http://localhost:8003 | REST API |
| 📚 API Documentation | http://localhost:8003/docs | Interactive API docs |
| 📈 MLflow UI | http://localhost:5000 | Native MLflow interface |
| 📊 Prometheus | http://localhost:9090 | Metrics and monitoring |
| 📉 Grafana | http://localhost:3000 | Dashboards (admin/admin) |

## 📚 Usage

### 1. Create Your First Experiment

#### Via Web Interface

1. Open http://localhost:8503
2. Navigate to "Create Experiment"
3. Enter experiment details:
   - Name: `my-first-experiment`
   - Learning Rate: `0.001`
   - Batch Size: `32`
   - Epochs: `100`
   - Model Type: `transformer`
4. Click "Create Experiment"
5. View results in MLflow UI at http://localhost:5000

#### Via API

```python
import requests

response = requests.post(
    "http://localhost:8003/api/experiments",
    json={
        "name": "model-training-v1",
        "parameters": {
            "learning_rate": 0.001,
            "batch_size": 32,
            "epochs": 100
        },
        "tags": {
            "model": "transformer",
            "dataset": "custom"
        }
    }
)

result = response.json()
print(f"Experiment ID: {result['experiment_id']}")
print(f"Run ID: {result['run_id']}")
```

#### Via cURL

```bash
curl -X POST http://localhost:8003/api/experiments \
  -H "Content-Type: application/json" \
  -d '{
    "name": "model-training-v1",
    "parameters": {
      "learning_rate": 0.001,
      "batch_size": 32,
      "epochs": 100
    },
    "tags": {
      "model": "transformer"
    }
  }'
```

### 2. List All Experiments

```bash
# Via API
curl http://localhost:8003/api/experiments

# Via Python
import requests
experiments = requests.get("http://localhost:8003/api/experiments").json()
for exp in experiments:
    print(f"{exp['name']}: {exp['experiment_id']}")
```

### 3. Python SDK Integration

```python
import mlflow

# Set tracking URI
mlflow.set_tracking_uri("http://localhost:5000")

# Create experiment
experiment_id = mlflow.create_experiment(
    "my-ml-experiment",
    tags={"team": "data-science", "project": "customer-churn"}
)

# Start run and log metrics
with mlflow.start_run(experiment_id=experiment_id):
    # Log parameters
    mlflow.log_param("learning_rate", 0.001)
    mlflow.log_param("batch_size", 32)
    mlflow.log_param("epochs", 100)
    
    # Log metrics
    for epoch in range(100):
        mlflow.log_metric("train_loss", 0.5 - epoch * 0.004, step=epoch)
        mlflow.log_metric("val_accuracy", 0.7 + epoch * 0.002, step=epoch)
    
    # Log model
    mlflow.sklearn.log_model(model, "model")
    
    # Log artifacts
    mlflow.log_artifact("confusion_matrix.png")
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file:

```env
# MLflow Configuration
MLFLOW_TRACKING_URI=http://mlflow:5000
DATABASE_URL=postgresql://mlflow:mlflow@postgres:5432/mlflow

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=false

# Security (Production)
SECRET_KEY=your-secret-key-here
ALLOWED_ORIGINS=*
```

### Custom MLflow Configuration

Edit `docker-compose.yml`:

```yaml
mlflow:
  environment:
    - MLFLOW_BACKEND_STORE_URI=postgresql://mlflow:mlflow@postgres:5432/mlflow
    - MLFLOW_ARTIFACT_ROOT=/mlflow/artifacts
    - MLFLOW_DEFAULT_ARTIFACT_ROOT=s3://my-bucket/mlflow-artifacts  # For S3
```

## 📊 Monitoring & Observability

### Prometheus Metrics

The backend exposes metrics at `/metrics`:

```bash
# View metrics
curl http://localhost:8003/metrics
```

**Available Metrics:**
- Request count and latency
- Error rates
- Experiment creation rate
- Database connection pool stats

### Grafana Dashboards

1. Access Grafana at http://localhost:3000
2. Login with `admin/admin`
3. Add Prometheus datasource: `http://prometheus:9090`
4. Import dashboard or create custom visualizations

**Key Metrics to Monitor:**
- API response time (p50, p95, p99)
- Request rate (req/s)
- Error rate (%)
- Database query performance
- MLflow server health

## 🧪 Testing

### Run Tests

```bash
# Install test dependencies
pip install pytest pytest-cov pytest-asyncio httpx

# Run all tests
pytest tests/ -v

# With coverage
pytest tests/ -v --cov=app --cov-report=html

# View coverage report
open htmlcov/index.html
```

### Integration Tests

```bash
# Start services
docker-compose up -d

# Run integration tests
pytest tests/integration/ -v

# Stop services
docker-compose down
```

### API Testing

```bash
# Health check
curl http://localhost:8003/health

# Create test experiment
curl -X POST http://localhost:8003/api/experiments \
  -H "Content-Type: application/json" \
  -d '{"name":"test","parameters":{"lr":0.01}}'

# List experiments
curl http://localhost:8003/api/experiments
```

## 📁 Project Structure

```
mlops-experiment-tracker/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application
│   │   ├── config.py            # Configuration
│   │   ├── api/
│   │   │   └── routes.py        # API endpoints
│   │   └── mlops/
│   │       └── experiment.py    # Experiment tracking
│   ├── tests/
│   └── requirements.txt
├── frontend/
│   ├── app.py                   # Streamlit UI
│   └── requirements.txt
├── monitoring/
│   ├── prometheus.yml           # Prometheus config
│   └── grafana/
│       └── dashboards/
├── docker-compose.yml           # Service orchestration
├── Dockerfile.backend
├── Dockerfile.frontend
├── Dockerfile.mlflow
├── .gitignore
├── .env.example
└── README.md
```

## 🛠️ Advanced Usage

### Model Registry

```python
import mlflow

# Register model
model_uri = f"runs:/{run_id}/model"
mlflow.register_model(model_uri, "my-model")

# Transition to production
client = mlflow.tracking.MlflowClient()
client.transition_model_version_stage(
    name="my-model",
    version=1,
    stage="Production"
)

# Load production model
model = mlflow.pyfunc.load_model("models:/my-model/Production")
predictions = model.predict(data)
```

### Experiment Comparison

```python
import mlflow

# Search experiments
experiments = mlflow.search_experiments()

# Search runs
runs = mlflow.search_runs(
    experiment_ids=["1"],
    filter_string="metrics.accuracy > 0.9",
    order_by=["metrics.accuracy DESC"]
)

# Compare runs
best_run = runs.iloc[0]
print(f"Best run: {best_run.run_id}")
print(f"Accuracy: {best_run['metrics.accuracy']}")
```

### Automated ML Pipeline

```python
import mlflow
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

mlflow.set_tracking_uri("http://localhost:5000")
mlflow.set_experiment("automated-training")

# Define hyperparameters
params = {
    "n_estimators": [100, 200, 300],
    "max_depth": [10, 20, 30],
    "min_samples_split": [2, 5, 10]
}

# Grid search with MLflow tracking
for n_est in params["n_estimators"]:
    for max_d in params["max_depth"]:
        for min_split in params["min_samples_split"]:
            with mlflow.start_run():
                # Log parameters
                mlflow.log_params({
                    "n_estimators": n_est,
                    "max_depth": max_d,
                    "min_samples_split": min_split
                })
                
                # Train model
                model = RandomForestClassifier(
                    n_estimators=n_est,
                    max_depth=max_d,
                    min_samples_split=min_split
                )
                model.fit(X_train, y_train)
                
                # Evaluate and log metrics
                accuracy = model.score(X_test, y_test)
                mlflow.log_metric("accuracy", accuracy)
                
                # Log model
                mlflow.sklearn.log_model(model, "model")
```

## 🚢 Deployment

### Production Deployment

```bash
# Use production compose file
docker-compose -f docker-compose.prod.yml up -d

# Scale backend for high availability
docker-compose up -d --scale backend=3

# Enable SSL/TLS (recommended)
# Update nginx configuration
```

### Cloud Deployment

#### AWS ECS

```bash
# Build and push images
docker build -t mlops-backend:latest -f Dockerfile.backend .
docker tag mlops-backend:latest your-ecr-repo/mlops-backend:latest
docker push your-ecr-repo/mlops-backend:latest

# Deploy using ECS task definitions
# Configure RDS PostgreSQL
# Set up ALB for load balancing
```

#### GCP Cloud Run

```bash
# Build and deploy
gcloud builds submit --tag gcr.io/your-project/mlops-backend
gcloud run deploy mlops-backend \
  --image gcr.io/your-project/mlops-backend \
  --platform managed \
  --region us-central1

# Use Cloud SQL for PostgreSQL
# Configure Cloud Storage for artifacts
```

#### Azure Container Apps

```bash
# Push to ACR
az acr build --registry your-registry \
  --image mlops-backend:latest \
  -f Dockerfile.backend .

# Deploy container app
az containerapp create \
  --name mlops-backend \
  --resource-group your-rg \
  --image your-registry.azurecr.io/mlops-backend:latest

# Use Azure Database for PostgreSQL
# Configure Blob Storage for artifacts
```

## 🔒 Security Best Practices

### Production Checklist

- [ ] Change default PostgreSQL password
- [ ] Enable MLflow authentication
- [ ] Use HTTPS/TLS for all services
- [ ] Implement API authentication (JWT)
- [ ] Change Grafana admin password
- [ ] Set up network isolation (VPC/VNet)
- [ ] Enable audit logging
- [ ] Regular security updates
- [ ] Implement rate limiting
- [ ] Set up backup strategy

### API Authentication Example

```python
from fastapi import Depends, HTTPException, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer()

async def verify_token(credentials: HTTPAuthorizationCredentials = Security(security)):
    token = credentials.credentials
    # Implement JWT verification
    if not is_valid_token(token):
        raise HTTPException(status_code=401, detail="Invalid token")
    return token

@router.post("/experiments", dependencies=[Depends(verify_token)])
async def create_experiment(request: ExperimentRequest):
    # Protected endpoint
    pass
```

## 🐛 Troubleshooting

### Common Issues

**MLflow not starting:**
```bash
# Check logs
docker logs mlops-experiment-tracker-mlflow-1

# Verify PostgreSQL connection
docker exec mlops-experiment-tracker-postgres-1 psql -U mlflow -c "\l"
```

**Permission errors:**
```bash
# Fix volume permissions
docker-compose down
docker volume rm mlops-experiment-tracker_mlflow-data
docker-compose up -d
```

**Out of disk space:**
```bash
# Clean up Docker
docker system prune -a --volumes

# Check Colima disk (macOS)
colima list
colima delete && colima start --disk 50
```

## 📈 Performance Optimization

### Database Tuning

```sql
-- PostgreSQL optimization
ALTER SYSTEM SET shared_buffers = '256MB';
ALTER SYSTEM SET effective_cache_size = '1GB';
ALTER SYSTEM SET maintenance_work_mem = '64MB';
ALTER SYSTEM SET checkpoint_completion_target = 0.9;
```

### API Optimization

```python
# Enable caching
from fastapi_cache import FastAPICache
from fastapi_cache.backends.redis import RedisBackend

@app.on_event("startup")
async def startup():
    redis = aioredis.from_url("redis://localhost")
    FastAPICache.init(RedisBackend(redis), prefix="mlops-cache")

# Use async database queries
# Implement connection pooling
# Enable response compression
```

## 🎯 Use Cases

1. **Model Training Tracking**: Track all hyperparameters and metrics
2. **A/B Testing**: Compare different model versions
3. **Model Registry**: Version control for production models
4. **Deployment Pipeline**: Automate model deployment
5. **Performance Monitoring**: Monitor models in production
6. **Team Collaboration**: Share experiments across teams
7. **Reproducibility**: Ensure experiments can be reproduced
8. **Compliance**: Audit trail for model decisions

## 📚 API Reference

### Endpoints

#### `POST /api/experiments`
Create a new experiment.

**Request:**
```json
{
  "name": "string",
  "parameters": {"key": "value"},
  "tags": {"key": "value"}
}
```

**Response:**
```json
{
  "experiment_id": "string",
  "run_id": "string",
  "name": "string",
  "parameters": {}
}
```

#### `GET /api/experiments`
List all experiments.

**Response:**
```json
[
  {
    "experiment_id": "string",
    "name": "string",
    "lifecycle_stage": "active"
  }
]
```

#### `GET /health`
Health check endpoint.

**Response:**
```json
{
  "status": "healthy"
}
```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Rahul**

- GitHub: [@Rahulrajtiwari](https://github.com/Rahulrajtiwari)
- LinkedIn: [linkedin.com/in/yourprofile](https://linkedin.com/in/yourprofile)
- Email: your.email@domain.com

## 🙏 Acknowledgments

- [MLflow](https://mlflow.org/) for experiment tracking
- [FastAPI](https://fastapi.tiangolo.com/) for the API framework
- [Prometheus](https://prometheus.io/) for monitoring
- [Grafana](https://grafana.com/) for visualization
- [PostgreSQL](https://www.postgresql.org/) for reliable storage

## 📚 Learning Resources

- [MLflow Documentation](https://mlflow.org/docs/latest/index.html)
- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [Prometheus Guide](https://prometheus.io/docs/introduction/overview/)
- [MLOps Best Practices](https://ml-ops.org/)

## ⭐ Show Your Support

Give a ⭐️ if this project helped you!

---

**Built with ❤️ for the ML/AI community**

