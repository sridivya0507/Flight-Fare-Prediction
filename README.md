
# ✈️ Flight Price Prediction Model

This project builds a machine learning model that predicts **flight ticket prices** based on key travel-related factors such as airline, route, stops, and timing. Using a **Random Forest Regressor**, the model learns pricing patterns from historical flight data and provides accurate fare estimations for future trips.

---

## 🔧 Technologies Used

* **Python (NumPy, Pandas)** – Data preprocessing and feature engineering
* **Scikit-Learn** – Model training using Random Forest Regressor
* **Pickle** – Saves trained model (`rf_model.pk1`) for reuse
* **Categorical Encoding** – Converts airline, destination, and source into numerical inputs
* **Feature Engineering** – Extracts journey date, time components, duration, and stop count

---

## 💡 Features

* Predicts flight ticket prices using structured user inputs
* Considers airline, destination, date, duration, and number of stops
* Uses a trained Random Forest model for high prediction reliability
* Fully modular design — model can be integrated into any application
* Supports rapid inference from minimal input features

---

## 📂 How It Works

1. **Input Features:**
   User provides airline, destination, travel date, total stops, departure/arrival times, and duration.

2. **Encoding & Preprocessing:**
   Categorical fields (airline, source, destination) are mapped to numerical values. Time-related fields are converted into model-friendly attributes.

3. **Model Prediction:**
   The Random Forest model (`rf_model.pk1`) processes the input vector and returns an estimated ticket price.

4. **Output:**
   The predicted flight fare is displayed as a numerical value based on historical pricing behavior. 

---

## 🚀 Benefits

* Provides fast and accurate fare predictions
* Helps users understand how various travel factors impact pricing
* Can be extended into dashboards, automation tools, or travel analytics systems
* Lightweight ML model that loads quickly and performs efficiently

## Key Achievement:
* Achieved 92% prediction accuracy (R² score) after hyperparameter tuning with GridSearchCV on a dataset of 10,000+ flight records.

