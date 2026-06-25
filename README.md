# 🚗 Car Price Predictor - Streamlit Web App

A machine learning-powered web application that predicts car prices based on various features like company, model, year, fuel type, and distance driven.

## 📋 Features

- **Interactive Web Interface**: Built with Streamlit for easy user interaction
- **Real-time Predictions**: Get instant car price estimates
- **Multiple Input Options**: Select from various car companies, models, and fuel types
- **Price Range Estimation**: Shows estimated price range (+/- 10%)
- **Beautiful UI**: Clean and intuitive dashboard layout

## 📊 Model Information

- **Algorithm**: Random Forest Regressor
- **Features Used**:
  - Company (manufacturer)
  - Car Model
  - Manufacturing Year
  - Fuel Type (Petrol/Diesel/CNG)
  - Distance Driven (in km)

## 🚀 Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Install Dependencies

```bash
pip install -r requirements_streamlit.txt
```

### Step 2: Run the Streamlit App

```bash
streamlit run app.py
```

The app will start on your default browser at `http://localhost:8501`

## 📁 Files Structure

```
CarPricePredictor/
├── car.ipynb                          # Jupyter notebook with model training
├── car_price_model.pkl               # Trained model (pickle file)
├── app.py                            # Streamlit web application
├── requirements_streamlit.txt        # Python dependencies
├── car_data.csv                      # Training dataset
└── README.md                         # This file
```

## 💻 How to Use

1. **Open the Application**: Run `streamlit run app.py`
2. **Select Car Details** from the sidebar:
   - Choose company (Maruti, Hyundai, Ford, etc.)
   - Select car model
   - Choose fuel type
   - Adjust manufacturing year
   - Set distance driven
3. **Click "Predict Price"** button
4. **View Results**: See the predicted price and estimated range

## 📈 Example

**Input:**

- Company: Hyundai
- Model: Creta
- Year: 2015
- Fuel Type: Diesel
- Distance: 45,000 km

**Output:**

- Predicted Price: ₹8,50,000 (approximately)
- Price Range: ₹7,65,000 - ₹9,35,000

## ⚠️ Important Notes

- The model predictions are based on historical data and market trends
- Actual prices may vary based on:
  - Car condition and maintenance history
  - Modifications and customizations
  - Regional market variations
  - Current market demand
- Use this tool as a reference, not as the sole determinant for car pricing

## 🛠️ Troubleshooting

### Model not found error

- Make sure `car_price_model.pkl` exists in the same directory as `app.py`
- Re-run the Jupyter notebook (car.ipynb) to regenerate the model

### Import errors

- Install all required packages: `pip install -r requirements_streamlit.txt`
- Verify Python version is 3.8 or higher: `python --version`

### Port already in use

Run on a different port:

```bash
streamlit run app.py --server.port 8502
```

## 📝 Model Training

To retrain the model with new data:

1. Open `car.ipynb` in Jupyter
2. Load your new dataset in the first cell
3. Run all cells
4. The model will be saved as `car_price_model.pkl`

## 🎯 Future Enhancements

- Add more features (mileage, transmission type, engine capacity)
- Include price history graphs
- Add multi-car comparison feature
- Export predictions to CSV
- Add model accuracy metrics display

## 📞 Support

For issues or questions, please refer to:

- Streamlit Documentation: https://docs.streamlit.io/
- Scikit-learn Documentation: https://scikit-learn.org/

---

**Created with ❤️ using Python, Scikit-learn, and Streamlit**
