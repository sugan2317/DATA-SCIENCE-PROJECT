# Voter Turnout Prediction System - Coimbatore 2026

A machine learning-based system to predict voter turnout for Coimbatore's 2026 elections.

## Project Structure

```
voter-turnout-prediction/
├── data/
│   ├── raw/                    # Original datasets
│   └── processed/              # Cleaned and merged data
├── src/
│   ├── preprocess.py           # Data preprocessing
│   ├── features.py             # Feature engineering
│   ├── train_model.py          # Model training
│   └── predict.py              # Prediction utilities
├── app/
│   └── dashboard.py            # Streamlit dashboard
├── models/                      # Saved model artifacts
└── requirements.txt
```

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Place your datasets in `data/raw/`:
   - `coimbatore_turnout_data.csv`
   - `coimbatore_demographics.csv`
   - `coimbatore_weather.csv`

## Workflow

1. **Preprocess Data** - Clean and merge datasets
2. **Engineer Features** - Create/select features
3. **Train Model** - Train RandomForestRegressor
4. **Run Dashboard** - `streamlit run app/dashboard.py`

## Status

⏳ Waiting for datasets to begin implementation.
