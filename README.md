# Machine-Learning-Deployment-with-Kubernetes

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)

A complete Machine Learning application that predicts sleep disorders based on health and lifestyle features. This project demonstrates the full ML workflow from data analysis and model training to containerization and Kubernetes deployment.

## 📋 Table of Contents

- [Overview](#overview)
- [Project Structure](#project-structure)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Quick Start](#quick-start)
- [Local Development](#local-development)
- [Docker Deployment](#docker-deployment)
- [Kubernetes Deployment](#kubernetes-deployment)
- [Model Information](#model-information)
- [API Reference](#api-reference)
- [Troubleshooting](#troubleshooting)

## 🎯 Overview

This project uses a **Random Forest Classifier** trained on sleep health and lifestyle data to predict the likelihood of sleep disorders. The model is deployed as an interactive **Streamlit** web application, containerized with **Docker**, and orchestrated with **Kubernetes** for high availability and scalability.

### Key Technologies
- **Machine Learning**: scikit-learn, pandas, numpy
- **Web Framework**: Streamlit
- **Containerization**: Docker
- **Orchestration**: Kubernetes (minikube for local development)
- **Model Serving**: Random Forest Classifier

## 📁 Project Structure

```
ml to k8s/
├── app.py                                      # Streamlit web application
├── Dockerfile                                  # Docker container configuration
├── requirements.txt                            # Python dependencies
├── test_predict.py                             # Test script for model validation
├── random_forest_sleep_disorder_model.joblib   # Trained ML model
└── manifest/
    ├── deployment.yaml                         # Kubernetes Deployment configuration
    └── service.yaml                            # Kubernetes Service configuration
```

## ✨ Features

- **Interactive UI**: User-friendly Streamlit interface for inputting health metrics
- **Real-time Predictions**: Instant sleep disorder predictions with confidence scores
- **Data Preprocessing**: Automatic feature encoding and scaling matching training pipeline
- **High Availability**: 2-replica Kubernetes deployment for redundancy
- **Health Checks**: Readiness and liveness probes for robust service
- **Containerized**: Fully Dockerized for consistent deployment across environments

### Input Features

The model accepts the following features:

**Categorical:**
- Gender
- Occupation
- BMI Category
- Blood Pressure

**Numeric:**
- Age
- Sleep Duration
- Quality of Sleep
- Physical Activity Level
- Stress Level
- Heart Rate
- Daily Steps

## 🔧 Prerequisites

### For Local Python Development
- Python 3.9+
- pip

### For Docker Deployment
- Docker Desktop (Windows/Mac) or Docker Engine (Linux)

### For Kubernetes Deployment
- Docker Desktop with Kubernetes enabled, OR
- minikube
- kubectl

## 🚀 Quick Start

### 1. Clone or Navigate to Project Directory

```powershell
cd "c:\Users\mayssen\Desktop\ml_k8s\ml to k8s"
```

### 2. Run with Docker (Recommended)

```powershell
# Build the Docker image
docker build -t sleep-predictor:latest .

# Run the container
docker run -d -p 8501:8501 --name sleep-predictor sleep-predictor:latest

# Access the app
# Open browser: http://localhost:8501
```

### 3. Deploy to Kubernetes

```powershell
# Start minikube (if not already running)
minikube start --driver=docker

# Tag and push image (replace with your Docker Hub username)
docker tag sleep-predictor:latest mayssenbha/sleep-predictor:latest
docker push mayssenbha/sleep-predictor:latest

# Apply Kubernetes manifests
kubectl apply -f manifest/deployment.yaml
kubectl apply -f manifest/service.yaml

# Access the application
minikube service sleep-predictor-service
```

## 💻 Local Development

### Install Dependencies

```powershell
# Create virtual environment (optional but recommended)
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install requirements
pip install -r requirements.txt
```

### Run Streamlit App Locally

```powershell
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

### Test Model Predictions

```powershell
python test_predict.py
```

This script validates that:
- The dataset loads correctly
- Preprocessing pipeline works
- Model can make predictions
- Output format is correct

## 🐳 Docker Deployment

### Build Image

```powershell
docker build -t sleep-predictor:latest .
```

### Run Container

```powershell
# Run in foreground
docker run -p 8501:8501 sleep-predictor:latest

# Run in background (detached)
docker run -d -p 8501:8501 --name sleep-predictor sleep-predictor:latest

# View logs
docker logs -f sleep-predictor

# Stop container
docker stop sleep-predictor

# Remove container
docker rm sleep-predictor
```

### Push to Docker Hub

```powershell
# Tag image with your Docker Hub username
docker tag sleep-predictor:latest <your-username>/sleep-predictor:latest

# Login to Docker Hub
docker login

# Push image
docker push <your-username>/sleep-predictor:latest
```

## ☸️ Kubernetes Deployment

### Prerequisites

Start minikube:
```powershell
minikube start --driver=docker
```

### Option 1: Using Docker Hub Image (Recommended for Production)

1. **Push image to Docker Hub** (see Docker section above)

2. **Update deployment.yaml** with your image:
   ```yaml
   image: <your-username>/sleep-predictor:latest
   imagePullPolicy: Always
   ```

3. **Deploy:**
   ```powershell
   kubectl apply -f manifest/deployment.yaml
   kubectl apply -f manifest/service.yaml
   ```

### Option 2: Using Local Image with Minikube

1. **Load local image into minikube:**
   ```powershell
   minikube image load sleep-predictor:latest
   ```

2. **Update deployment.yaml:**
   ```yaml
   image: docker.io/library/sleep-predictor:latest
   imagePullPolicy: Never
   ```

3. **Deploy:**
   ```powershell
   kubectl apply -f manifest/deployment.yaml
   kubectl apply -f manifest/service.yaml
   ```

### Verify Deployment

```powershell
# Check deployment status
kubectl get deployments

# Check pods (should show 2 running pods)
kubectl get pods

# Check service
kubectl get svc

# View pod logs
kubectl logs -l app=sleep-predictor

# Describe deployment for details
kubectl describe deployment sleep-predictor-deployment
```

### Access Application

```powershell
# Get service URL and open in browser
minikube service sleep-predictor-service

# Or get URL only
minikube service sleep-predictor-service --url

# For NodePort access
# Get minikube IP
minikube ip
# Access at: http://<minikube-ip>:30001
```

### Scale Deployment

```powershell
# Scale to 3 replicas
kubectl scale deployment sleep-predictor-deployment --replicas=3

# Verify
kubectl get pods
```

### Update Application

```powershell
# After making changes, rebuild and push image
docker build -t <your-username>/sleep-predictor:latest .
docker push <your-username>/sleep-predictor:latest

# Restart deployment to pull new image
kubectl rollout restart deployment/sleep-predictor-deployment

# Watch rollout status
kubectl rollout status deployment/sleep-predictor-deployment
```

### Clean Up

```powershell
# Delete deployment and service
kubectl delete -f manifest/deployment.yaml
kubectl delete -f manifest/service.yaml

# Or delete by name
kubectl delete deployment sleep-predictor-deployment
kubectl delete service sleep-predictor-service

# Stop minikube
minikube stop

# Delete minikube cluster
minikube delete
```

## 🤖 Model Information

### Training

The model was trained using the Jupyter notebook: `sleep_health_data_analysis_and_disorder_prediction.ipynb`
Data source: [Sleep_health_and_lifestyle_dataset.csv](https://www.kaggle.com/datasets/mdsultanulislamovi/sleep-disorder-diagnosis-dataset)

**Algorithm**: Random Forest Classifier
- **Estimators**: 100 trees
- **Random State**: 42 (for reproducibility)

### Features Used

The model uses **11 features** after preprocessing:
- 4 categorical features (label encoded)
- 7 numeric features (standardized)

### Preprocessing Pipeline

1. **Categorical encoding**: LabelEncoder for categorical features
2. **Feature scaling**: StandardScaler for numeric features
3. **Missing values**: Dropped during training (dataset was clean)

### Performance

The model performance metrics are available in the training notebook. The model provides:
- Prediction class (Sleep Disorder type)
- Confidence score (probability of predicted class)

## 📡 API Reference

### Streamlit Interface

The application provides an interactive sidebar with input fields for all features:

#### Categorical Inputs (Dropdowns)
- **Gender**: Dropdown of unique values from dataset
- **Occupation**: Dropdown of unique values from dataset
- **BMI Category**: Dropdown of unique values from dataset
- **Blood Pressure**: Dropdown of unique values from dataset

#### Numeric Inputs (Sliders/Number Inputs)
- **Age**: Number input with min/max from dataset
- **Sleep Duration**: Slider with range from dataset
- **Quality of Sleep**: Slider with range from dataset
- **Physical Activity Level**: Slider with range from dataset
- **Stress Level**: Slider with range from dataset
- **Heart Rate**: Slider with range from dataset
- **Daily Steps**: Slider with range from dataset

#### Output
After clicking "Predict", the app displays:
- **Predicted Sleep Disorder**: Human-readable class label
- **Confidence Score**: Probability (0-1) of the prediction
- **Input Summary**: JSON representation of all input values


## 📝 Configuration

### Kubernetes Resources

The deployment is configured with:
- **Replicas**: 2 (for high availability)
- **Memory Request**: 512Mi
- **Memory Limit**: 1Gi
- **CPU Request**: 500m
- **CPU Limit**: 1 core
- **Service Type**: NodePort (port 30001)

### Health Checks

**Readiness Probe**:
- Path: `/`
- Port: 8501
- Initial Delay: 10s
- Period: 5s

**Liveness Probe**:
- Path: `/`
- Port: 8501
- Initial Delay: 20s
- Period: 10s

### Environment Variables

- `STREAMLIT_SERVER_HEADLESS=true`: Run Streamlit in headless mode (required for containers)

## 🤝 Contributing

To extend or modify this project:

1. Update model: Retrain in the Jupyter notebook and save new `.joblib` file
2. Update app: Modify `app.py` for UI changes
3. Rebuild image: `docker build -t sleep-predictor:latest .`
4. Redeploy: Apply updated Kubernetes manifests

## 📄 License

This project is provided as-is for educational and demonstration purposes.

## 👥 Authors

- Developed using data analysis and model training notebook
- Streamlit application and Kubernetes deployment configured for production use

## 🔗 Related Resources

- [Streamlit Documentation](https://docs.streamlit.io)
- [scikit-learn Documentation](https://scikit-learn.org)
- [Kubernetes Documentation](https://kubernetes.io/docs)
- [Docker Documentation](https://docs.docker.com)
- [Minikube Documentation](https://minikube.sigs.k8s.io/docs)

---

**Built with ❤️ using Python, Streamlit, Docker, and Kubernetes**
