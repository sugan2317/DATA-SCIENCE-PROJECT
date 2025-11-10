# Voter Turnout Prediction Project - Complete Summary

## Project Overview

This project predicts voter turnout percentage for Coimbatore (Tamil Nadu) constituencies in the 2026 elections using machine learning. The system uses historical election data, demographics, and weather information to make accurate predictions.

## What We Built

### 1. Data Pipeline
- **Data Loading**: Three datasets were loaded and merged
  - Historical turnout data (2011, 2016, 2021)
  - Demographics data (literacy, urban/rural ratio, youth, female percentage)
  - Weather data (temperature, rainfall, humidity)

- **Data Cleaning**: 
  - Handled missing values using median for numeric and mode for categorical
  - Detected and capped outliers using IQR method
  - Created additional features like previous turnout, turnout change, and interaction terms

### 2. Machine Learning Models

We trained and compared three different models:

1. **Linear Regression**: Simple baseline model
2. **Random Forest Regressor**: Tree-based ensemble model (100 trees)
3. **XGBoost Regressor**: Gradient boosting model (100 estimators)

**Results**: Linear Regression performed best with highest R² score (0.9368) and lowest error metrics (MAE: 0.52%, RMSE: 0.74%).

### 3. Model Evaluation

Each model was evaluated using:
- **MAE (Mean Absolute Error)**: Average prediction error
- **RMSE (Root Mean Squared Error)**: Penalizes larger errors more
- **R² Score**: How well the model explains variance (closer to 1 is better)

The best model was selected based on these metrics and saved for future predictions.

### 4. Feature Importance (SHAP)

We used SHAP (SHapley Additive exPlanations) to understand which features matter most:
- Created visualizations showing feature impact
- Identified top contributing factors to voter turnout
- Helps explain model predictions in human terms

### 5. 2026 Predictions

The trained model predicts turnout for all constituencies in 2026:
- Uses 2021 data as baseline
- Projects population growth
- Accounts for historical trends
- Provides change estimates from 2021

### 6. Streamlit Dashboard

A user-friendly web dashboard that shows:
- **Predictions Tab**: 2026 turnout predictions for all constituencies
- **Historical Trends Tab**: Turnout patterns over years with interactive charts
- **Feature Importance Tab**: Which factors influence turnout most
- **Summary Tab**: Project overview and insights

## Key Findings

### Most Important Features
Based on SHAP analysis, the most influential factors for voter turnout are:
1. Previous turnout (historical pattern)
2. Literacy rate
3. Urban population ratio
4. Youth population ratio
5. Weather conditions (temperature, rainfall)

### Predictions for 2026
The model predicts turnout changes for each constituency based on:
- Historical trends
- Demographics
- Weather patterns
- Population growth

## Technical Stack

- **Python Libraries**: pandas, numpy, scikit-learn, xgboost, shap, streamlit, plotly
- **Models**: Linear Regression, Random Forest, XGBoost
- **Evaluation**: MAE, RMSE, R² Score
- **Explainability**: SHAP values
- **Visualization**: Plotly interactive charts

## How to Use

1. **Preprocess Data**: `python -m src.data_loading_preprocessing`
2. **Train Models**: `python -m src.model_training_evaluation`
3. **Analyze Features**: `python -m src.feature_importance_shap`
4. **Run Dashboard**: `streamlit run app.py`

## Project Structure

```
project/
├── data/
│   ├── raw/                    # Original datasets
│   └── processed/               # Cleaned and merged data
├── src/
│   ├── data_loading_preprocessing.py    # Data pipeline
│   ├── model_training_evaluation.py     # Model training
│   └── feature_importance_shap.py      # Feature analysis
├── models/                      # Saved models
├── figures/                     # SHAP plots
├── app.py                       # Streamlit dashboard
└── requirements.txt             # Dependencies
```

## Conclusion

This project successfully predicts voter turnout for 2026 elections using machine learning. The Linear Regression model provides accurate predictions with good explainability through SHAP values. The Streamlit dashboard makes it easy to explore predictions, trends, and feature importance.

The system is ready to use and can be extended with more data or additional features as they become available.

