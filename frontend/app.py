"""Streamlit UI for MLOps Experiment Tracker"""
import os
import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://localhost:8003")
MLFLOW_URL = os.getenv("MLFLOW_URL", "http://localhost:5000")

st.set_page_config(page_title="MLOps Tracker", page_icon="🔬", layout="wide")
st.title("🔬 MLOps Experiment Tracker")
st.markdown("**Track experiments, manage models, and deploy with MLflow**")

with st.sidebar:
    st.header("🎯 Navigation")
    page = st.radio("Select:", ["Create Experiment", "View Experiments", "MLflow UI"])
    st.markdown("---")
    st.markdown("### 🔌 Status")
    try:
        response = requests.get(f"{API_URL}/health", timeout=5)
        st.success("✅ API Connected" if response.status_code == 200 else "❌ API Error")
    except:
        st.error("❌ Cannot reach API")

if page == "Create Experiment":
    st.header("📊 Create New Experiment")
    name = st.text_input("Experiment Name:", placeholder="model-training-v1")
    col1, col2 = st.columns(2)
    with col1:
        learning_rate = st.number_input("Learning Rate:", value=0.001, format="%.4f")
        batch_size = st.number_input("Batch Size:", value=32, step=1)
    with col2:
        epochs = st.number_input("Epochs:", value=100, step=1)
        model_type = st.selectbox("Model Type:", ["transformer", "cnn", "rnn", "mlp"])
    
    if st.button("🚀 Create Experiment", type="primary"):
        if name:
            with st.spinner("Creating experiment..."):
                try:
                    response = requests.post(f"{API_URL}/api/experiments", json={
                        "name": name,
                        "parameters": {"learning_rate": learning_rate, "batch_size": batch_size, "epochs": epochs},
                        "tags": {"model": model_type}
                    })
                    if response.status_code == 200:
                        data = response.json()
                        st.success("✅ Experiment created!")
                        st.json(data)
                    else:
                        st.error(f"❌ Failed: {response.text}")
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")

elif page == "View Experiments":
    st.header("📋 Experiments")
    if st.button("🔄 Refresh"):
        st.rerun()
    try:
        response = requests.get(f"{API_URL}/api/experiments")
        if response.status_code == 200:
            experiments = response.json()
            if experiments:
                for exp in experiments:
                    with st.expander(f"📊 {exp['name']}"):
                        st.write(f"**ID:** {exp['experiment_id']}")
                        st.write(f"**Status:** {exp['lifecycle_stage']}")
            else:
                st.info("No experiments found")
        else:
            st.error("Failed to load experiments")
    except Exception as e:
        st.error(f"Error: {str(e)}")

else:
    st.header("🔗 MLflow UI")
    st.markdown(f"**MLflow UI:** [{MLFLOW_URL}]({MLFLOW_URL})")
    st.info("Click the link above to access the MLflow UI for detailed experiment tracking, model registry, and deployment management.")
    st.markdown("### Features in MLflow UI:")
    st.markdown("- 📊 View all experiments and runs")
    st.markdown("- 📈 Compare metrics and parameters")
    st.markdown("- 🗄️ Manage model registry")
    st.markdown("- 🚀 Deploy models to staging/production")

st.markdown("---")
st.markdown("<div style='text-align: center; color: #666;'><p>Built with MLflow, FastAPI, and Streamlit</p></div>", unsafe_allow_html=True)


