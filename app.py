import streamlit as st
import joblib
import pandas as pd
import numpy as np

# Set page configuration
st.set_page_config(
    page_title="Car Price Predictor",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #f0f2f6;
    }
    .stMetric {
        background-color: white;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    h1 {
        color: #1f77b4;
        text-align: center;
    }
    h2 {
        color: #1f77b4;
    }
    </style>
    """, unsafe_allow_html=True)

# Title
st.title("🚗 Car Price Predictor")
st.markdown("---")

# Load the trained model and dataframe
try:
    model = joblib.load('car_price_model.pkl')
    df = joblib.load('car_data_processed.pkl')
    st.success("✅ Model and data loaded successfully!")
except FileNotFoundError as e:
    st.error(f"❌ File not found: {str(e)}")
    st.error("Please make sure 'car_price_model.pkl' and 'car_data_processed.pkl' exist in the current directory.")
    st.stop()

# Sidebar for inputs
st.sidebar.header("📋 Car Details")

# Get dynamic options from dataframe
companies = sorted(df['company'].unique().tolist())
fuel_types = sorted(df['fuel_type'].unique().tolist())

# Create columns for better layout
col1, col2 = st.sidebar.columns(2)

with col1:
    company = st.selectbox("Company", companies)
    year = st.slider("Year", min_value=2000, max_value=2024, value=2015, step=1)

# Get car models for selected company
company_models = sorted(df[df['company'] == company]['car_model'].unique().tolist())

with col2:
    fuel_type = st.selectbox("Fuel Type", fuel_types)
    car_model = st.selectbox("Car Model", company_models)

distance = st.sidebar.slider("Distance Driven (in km)", min_value=0, max_value=500000, value=50000, step=1000)

# Create prediction button
st.sidebar.markdown("---")
predict_button = st.sidebar.button("🔮 Predict Price", key="predict_btn", use_container_width=True)

# Make prediction
if predict_button:
    try:
        # Create input dataframe with the same features the model expects
        input_data = pd.DataFrame({
            'company': [company],
            'car_model': [car_model],
            'fuel_type': [fuel_type],
            'year': [year],
            'distance': [distance]
        })
        
        # Make prediction
        predicted_price = model.predict(input_data)[0]
        
        # Display results
        st.markdown("---")
        st.subheader("📊 Prediction Result")
        
        # Display input details
        st.markdown("### 📝 Input Details")
        details_col1, details_col2, details_col3 = st.columns(3)
        
        with details_col1:
            st.info(f"**Company:** {company}")
            st.info(f"**Model:** {car_model}")
        
        with details_col2:
            st.info(f"**Year:** {year}")
            st.info(f"**Fuel Type:** {fuel_type}")
        
        with details_col3:
            st.info(f"**Distance:** {distance:,} km")
        
        # Price range estimation
        st.markdown("### 💡 Price Estimate")
        st.warning(f"Estimated price range: **₹{predicted_price:,.2f}**")
        
    except Exception as e:
        st.error(f"❌ Error making prediction: {str(e)}")
