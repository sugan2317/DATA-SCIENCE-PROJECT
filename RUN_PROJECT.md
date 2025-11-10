# How to Run the Complete ML Project

## Step-by-Step Execution Guide

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Preprocess Data
```bash
python -m src.data_loading_preprocessing
```
This will:
- Load and merge all three datasets
- Handle missing values
- Detect and handle outliers
- Create additional features
- Save processed data to `data/processed/processed_data.csv`

### Step 3: Train Models
```bash
python -m src.model_training_evaluation
```
This will:
- Train Linear Regression, Random Forest, and XGBoost models
- Compare all models
- Select the best model
- Predict 2026 turnout for all constituencies
- Save model and predictions

### Step 4: Analyze Feature Importance (Optional)
```bash
python -m src.feature_importance_shap
```
This will:
- Calculate SHAP values
- Create feature importance visualizations
- Save plots to `figures/` directory

### Step 5: Run Dashboard
```bash
streamlit run app.py
```
This will:
- Launch the Streamlit dashboard
- Display predictions, trends, and feature importance
- Open in browser at `http://localhost:8501`

## Quick Start (All Steps)
```bash
# Install dependencies
pip install -r requirements.txt

# Run preprocessing
python -m src.data_loading_preprocessing

# Train models
python -m src.model_training_evaluation

# Analyze features (optional)
python -m src.feature_importance_shap

# Run dashboard
streamlit run app.py
```

## Project Outputs

### Data Files
- `data/processed/processed_data.csv` - Cleaned and merged dataset
- `data/processed/predictions_2026.csv` - 2026 turnout predictions
- `data/processed/feature_importance.csv` - Feature importance rankings

### Model Files
- `models/linear_regression_model.pkl` - Best trained model
- `models/feature_names.pkl` - Feature names
- `models/scaler.pkl` - Feature scaler

### Visualizations
- `figures/shap_summary.png` - SHAP summary plot
- `figures/shap_bar.png` - Feature importance bar chart

## Dashboard Features

1. **Predictions Tab**: View 2026 turnout predictions for all constituencies
2. **Historical Trends Tab**: Interactive charts showing turnout over years
3. **Feature Importance Tab**: See which features influence turnout most
4. **Summary Tab**: Project overview and insights

## Model Performance

**Best Model**: Linear Regression
- **R² Score**: 0.9368
- **MAE**: 0.52%
- **RMSE**: 0.74%

## 2026 Predictions

The model predicts turnout changes for all constituencies:
- Coimbatore North: 74.48% (+2.18%)
- Coimbatore South: 71.69% (+1.19%)
- Gandhipuram: 72.95% (+1.75%)
- Pollachi: 76.13% (+0.53%)
- Sulur: 74.08% (+0.68%)

## Most Important Features

1. Literacy Rate
2. Voter Density
3. Literacy-Urban Interaction
4. Urban Population Ratio
5. Rainfall

