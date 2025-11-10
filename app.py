"""
Streamlit Dashboard for Voter Turnout Prediction
Simple and clean dashboard to display predictions, feature importance, and trends.
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import pickle
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="Voter Turnout Prediction - Coimbatore 2026",
    page_icon="🗳️",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .prediction-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    """Load processed data"""
    base_path = Path(__file__).parent
    data_path = base_path / "data" / "processed" / "processed_data.csv"
    return pd.read_csv(data_path)


@st.cache_data
def load_predictions():
    """Load 2026 predictions"""
    base_path = Path(__file__).parent
    predictions_path = base_path / "data" / "processed" / "predictions_2026.csv"
    if predictions_path.exists():
        return pd.read_csv(predictions_path)
    return None


@st.cache_data
def load_feature_importance():
    """Load feature importance data"""
    base_path = Path(__file__).parent
    importance_path = base_path / "data" / "processed" / "feature_importance.csv"
    if importance_path.exists():
        return pd.read_csv(importance_path)
    return None


@st.cache_resource
def load_model():
    """Load trained model"""
    base_path = Path(__file__).parent
    models_path = base_path / "models"
    
    # Try to load best model
    model_files = {
        'random_forest': models_path / "random_forest_model.pkl",
        'xgboost': models_path / "xgboost_model.pkl",
        'linear_regression': models_path / "linear_regression_model.pkl"
    }
    
    for name, path in model_files.items():
        if path.exists():
            with open(path, 'rb') as f:
                model = pickle.load(f)
            return model, name
    
    return None, None


def main():
    """Main dashboard function"""
    # Header
    st.markdown('<h1 class="main-header">🗳️ Voter Turnout Prediction System</h1>', unsafe_allow_html=True)
    st.markdown("### Coimbatore (Tamil Nadu) Elections 2026")
    
    # Load data
    try:
        df = load_data()
        predictions_df = load_predictions()
        importance_df = load_feature_importance()
        model, model_name = load_model()
        
        if model is None:
            st.error("⚠️ Model not found! Please run the training script first: `python -m src.model_training_evaluation`")
            st.stop()
        
        # Sidebar
        st.sidebar.header("📊 Dashboard Controls")
        
        # Constituency filter
        constituencies = sorted(df['constituency'].unique())
        selected_constituency = st.sidebar.selectbox(
            "Select Constituency",
            constituencies
        )
        
        # Filter data
        constituency_df = df[df['constituency'] == selected_constituency].copy()
        
        # Main content tabs
        tab1, tab2, tab3, tab4 = st.tabs(["📈 Predictions", "📊 Historical Trends", "🔍 Feature Importance", "📋 Summary"])
        
        # Tab 1: Predictions
        with tab1:
            st.subheader("2026 Turnout Predictions")
            
            if predictions_df is not None:
                # Filter predictions for selected constituency
                constituency_pred = predictions_df[predictions_df['constituency'] == selected_constituency]
                
                if len(constituency_pred) > 0:
                    pred_row = constituency_pred.iloc[0]
                    
                    # Prediction card
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.metric(
                            "Predicted Turnout (2026)",
                            f"{pred_row['predicted_turnout_2026']:.2f}%",
                            delta=f"{pred_row['change']:.2f}%"
                        )
                    
                    with col2:
                        st.metric(
                            "Previous Turnout (2021)",
                            f"{pred_row['previous_turnout_2021']:.2f}%"
                        )
                    
                    with col3:
                        change = pred_row['change']
                        st.metric(
                            "Change",
                            f"{change:+.2f}%",
                            delta=f"{change:.2f}%" if change > 0 else f"{change:.2f}%"
                        )
                    
                    # All predictions table
                    st.subheader("All Constituencies - 2026 Predictions")
                    st.dataframe(
                        predictions_df[['constituency', 'predicted_turnout_2026', 'previous_turnout_2021', 'change']],
                        use_container_width=True,
                        hide_index=True
                    )
                else:
                    st.warning("No prediction available for selected constituency")
            else:
                st.warning("⚠️ Predictions not found! Please run the training script first.")
        
        # Tab 2: Historical Trends
        with tab2:
            st.subheader(f"Historical Turnout Trends - {selected_constituency}")
            
            # Turnout trend chart
            fig_trend = px.line(
                constituency_df.sort_values('year'),
                x='year',
                y='turnout_percentage',
                title=f'Turnout Trend - {selected_constituency}',
                markers=True,
                labels={'turnout_percentage': 'Turnout Percentage (%)', 'year': 'Year'}
            )
            fig_trend.update_layout(height=400)
            st.plotly_chart(fig_trend, use_container_width=True)
            
            # Historical data table
            st.subheader("Historical Data")
            st.dataframe(
                constituency_df[['year', 'turnout_percentage', 'registered_voters', 'literacy_rate', 'urban_population_ratio']],
                use_container_width=True,
                hide_index=True
            )
        
        # Tab 3: Feature Importance
        with tab3:
            st.subheader("Feature Importance Analysis")
            
            if importance_df is not None:
                # Top 10 features
                top_features = importance_df.head(10).sort_values('Mean_Importance', ascending=True)
                
                # Bar chart
                fig_importance = px.bar(
                    top_features,
                    x='Mean_Importance',
                    y='Feature',
                    orientation='h',
                    title='Top 10 Most Important Features',
                    labels={'Mean_Importance': 'Mean |SHAP Value|', 'Feature': 'Feature Name'},
                    color='Mean_Importance',
                    color_continuous_scale='Blues'
                )
                fig_importance.update_layout(height=500)
                st.plotly_chart(fig_importance, use_container_width=True)
                
                # Feature importance table
                st.subheader("All Features - Importance Ranking")
                st.dataframe(
                    importance_df[['Feature', 'Mean_Importance']],
                    use_container_width=True,
                    hide_index=True
                )
            else:
                st.warning("⚠️ Feature importance data not found! Please run: `python -m src.feature_importance_shap`")
        
        # Tab 4: Summary
        with tab4:
            st.subheader("Project Summary")
            
            st.markdown("""
            ### 📊 Model Performance
            
            The voter turnout prediction model has been trained using historical data from 2011, 2016, and 2021 elections.
            
            **Model Used:** Random Forest Regressor (Best performing model)
            
            **Key Features:**
            - Historical turnout data
            - Demographics (literacy rate, urban/rural ratio, youth population, female percentage)
            - Weather conditions (temperature, rainfall, humidity)
            - Derived features (previous turnout, turnout change, interactions)
            
            ### 🎯 2026 Predictions
            
            The model predicts voter turnout for all Coimbatore constituencies in 2026 based on:
            - Latest available data (2021)
            - Projected population growth
            - Average weather conditions
            - Historical trends
            
            ### 📈 Key Insights
            
            1. **Most Important Features:** Check the Feature Importance tab to see which factors most influence turnout
            2. **Trends:** Historical data shows turnout patterns over the years
            3. **Predictions:** 2026 turnout predictions for each constituency
            
            ### 🔧 Technical Details
            
            - **Preprocessing:** Missing value handling, outlier detection, feature scaling
            - **Models Tested:** Linear Regression, Random Forest, XGBoost
            - **Evaluation Metrics:** MAE, RMSE, R² Score
            - **Explainability:** SHAP values for feature importance
            """)
            
            # Model info
            if model_name:
                st.info(f"**Current Model:** {model_name.replace('_', ' ').title()}")
    
    except FileNotFoundError as e:
        st.error(f"⚠️ Data file not found: {e}")
        st.info("Please run the preprocessing script first: `python -m src.data_loading_preprocessing`")
    except Exception as e:
        st.error(f"⚠️ Error loading dashboard: {e}")
        st.exception(e)


if __name__ == "__main__":
    main()

