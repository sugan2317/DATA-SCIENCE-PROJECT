# Voter Turnout Prediction System - Project Structure

## High-Level Architecture

```
voter-turnout-prediction/
├── data/
│   ├── raw/                          # Original datasets (to be uploaded)
│   │   ├── coimbatore_turnout_data.csv
│   │   ├── coimbatore_demographics.csv
│   │   └── coimbatore_weather.csv
│   └── processed/                    # Cleaned and merged data
│       └── merged_data.csv
│
├── src/
│   ├── __init__.py
│   ├── preprocess.py                 # Data cleaning and preprocessing
│   ├── features.py                   # Feature engineering
│   ├── train_model.py                # Model training script
│   └── predict.py                    # Prediction utilities
│
├── app/
│   ├── __init__.py
│   └── dashboard.py                  # Streamlit dashboard
│
├── models/                            # Saved model artifacts
│   ├── turnout_model.pkl
│   └── feature_names.pkl
│
├── requirements.txt                  # Python dependencies
└── README.md                         # Project documentation
```

## Component Responsibilities

### Data Layer (`data/`)
- **raw/**: Store original uploaded datasets
- **processed/**: Store cleaned and merged datasets

### Source Code (`src/`)
- **preprocess.py**: 
  - Load and merge datasets
  - Handle missing values
  - Data type conversions
  - Basic cleaning operations

- **features.py**:
  - Feature engineering
  - Create derived features if needed
  - Feature selection utilities

- **train_model.py**:
  - Load processed data
  - Train-test split
  - Train RandomForestRegressor
  - Evaluate model performance
  - Save model artifacts

- **predict.py**:
  - Load trained model
  - Make predictions
  - Format predictions for display

### Application Layer (`app/`)
- **dashboard.py**:
  - Streamlit UI
  - Constituency filter dropdown
  - Display predictions
  - Simple visualizations (charts)

### Models (`models/`)
- Store trained model pickle files
- Store feature names for consistency

## Technology Stack

- **Data Processing**: pandas, numpy
- **Machine Learning**: scikit-learn (RandomForestRegressor)
- **Visualization**: plotly (for interactive charts)
- **Web Framework**: streamlit
- **Model Persistence**: pickle

## Development Workflow

1. **Data Preprocessing** → Clean and merge datasets
2. **Feature Engineering** → Create/select features
3. **Model Training** → Train and save RandomForestRegressor
4. **Dashboard Development** → Build Streamlit UI
5. **Testing** → Verify predictions and UI functionality

## Notes

- No authentication system (to be added later)
- Simple and functional first
- Wait for dataset column names before coding
- Focus on core functionality

