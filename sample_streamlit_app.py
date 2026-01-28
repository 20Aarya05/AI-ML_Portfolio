"""
Sample Streamlit App with Portfolio Integration
This demonstrates how to create a Streamlit app that seamlessly integrates with the AI Portfolio
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from streamlit_return_nav import add_return_navigation, add_portfolio_branding, create_demo_sidebar

# Configure the page
st.set_page_config(
    page_title="AI Portfolio Demo",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Add portfolio integration
add_return_navigation()
add_portfolio_branding()

# Main app
def main():
    st.title("🤖 AI Portfolio - Interactive Demo")
    st.markdown("### Experience the power of AI through interactive demonstrations")
    
    # Create demo sidebar
    create_demo_sidebar()
    
    # Main content tabs
    tab1, tab2, tab3, tab4 = st.tabs(["🔍 Data Analysis", "🧠 ML Models", "📊 Visualizations", "⚙️ Settings"])
    
    with tab1:
        data_analysis_demo()
    
    with tab2:
        ml_models_demo()
    
    with tab3:
        visualizations_demo()
    
    with tab4:
        settings_demo()

def data_analysis_demo():
    """Data Analysis demonstration"""
    st.header("Data Analysis Demo")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Upload Your Data")
        uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
        
        if uploaded_file is None:
            st.info("Upload a CSV file or use sample data")
            use_sample = st.button("Use Sample Data")
            if use_sample:
                # Generate sample data
                data = generate_sample_data()
                st.session_state['data'] = data
        else:
            data = pd.read_csv(uploaded_file)
            st.session_state['data'] = data
            st.success(f"Loaded {len(data)} rows of data")
    
    with col2:
        if 'data' in st.session_state:
            data = st.session_state['data']
            
            st.subheader("Data Preview")
            st.dataframe(data.head(), use_container_width=True)
            
            st.subheader("Quick Statistics")
            col_stats1, col_stats2, col_stats3 = st.columns(3)
            
            with col_stats1:
                st.metric("Total Rows", len(data))
            with col_stats2:
                st.metric("Total Columns", len(data.columns))
            with col_stats3:
                st.metric("Missing Values", data.isnull().sum().sum())

def ml_models_demo():
    """Machine Learning Models demonstration"""
    st.header("ML Models Demo")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Model Configuration")
        
        model_type = st.selectbox(
            "Select Model Type",
            ["Linear Regression", "Random Forest", "Neural Network", "SVM"]
        )
        
        if model_type == "Random Forest":
            n_estimators = st.slider("Number of Estimators", 10, 200, 100)
            max_depth = st.slider("Max Depth", 1, 20, 10)
        elif model_type == "Neural Network":
            hidden_layers = st.slider("Hidden Layers", 1, 5, 2)
            neurons = st.slider("Neurons per Layer", 10, 200, 50)
        
        train_model = st.button("Train Model", type="primary")
    
    with col2:
        st.subheader("Model Results")
        
        if train_model:
            with st.spinner("Training model..."):
                # Simulate model training
                import time
                time.sleep(2)
                
                # Generate fake results
                accuracy = np.random.uniform(0.85, 0.95)
                precision = np.random.uniform(0.80, 0.90)
                recall = np.random.uniform(0.75, 0.85)
                
                col_metric1, col_metric2, col_metric3 = st.columns(3)
                
                with col_metric1:
                    st.metric("Accuracy", f"{accuracy:.3f}")
                with col_metric2:
                    st.metric("Precision", f"{precision:.3f}")
                with col_metric3:
                    st.metric("Recall", f"{recall:.3f}")
                
                # Confusion matrix visualization
                st.subheader("Confusion Matrix")
                conf_matrix = np.random.randint(0, 100, (2, 2))
                fig = px.imshow(conf_matrix, 
                               labels=dict(x="Predicted", y="Actual"),
                               x=['Class 0', 'Class 1'],
                               y=['Class 0', 'Class 1'],
                               color_continuous_scale='Blues')
                st.plotly_chart(fig, use_container_width=True)

def visualizations_demo():
    """Data Visualizations demonstration"""
    st.header("Interactive Visualizations")
    
    # Generate sample data for visualization
    data = generate_sample_data()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Time Series Analysis")
        fig1 = px.line(data, x='date', y='value', 
                      title='Time Series Data',
                      color='category')
        st.plotly_chart(fig1, use_container_width=True)
        
        st.subheader("Distribution Analysis")
        fig3 = px.histogram(data, x='value', color='category',
                           title='Value Distribution by Category')
        st.plotly_chart(fig3, use_container_width=True)
    
    with col2:
        st.subheader("Correlation Heatmap")
        numeric_data = data.select_dtypes(include=[np.number])
        corr_matrix = numeric_data.corr()
        fig2 = px.imshow(corr_matrix, 
                        title='Feature Correlation Matrix',
                        color_continuous_scale='RdBu')
        st.plotly_chart(fig2, use_container_width=True)
        
        st.subheader("3D Scatter Plot")
        fig4 = px.scatter_3d(data, x='value', y='score', z='rating',
                            color='category',
                            title='3D Feature Space')
        st.plotly_chart(fig4, use_container_width=True)

def settings_demo():
    """Settings and Configuration"""
    st.header("Demo Settings")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Appearance")
        theme = st.selectbox("Color Theme", ["Default", "Dark", "Light", "Custom"])
        
        if theme == "Custom":
            primary_color = st.color_picker("Primary Color", "#6366f1")
            secondary_color = st.color_picker("Secondary Color", "#8b5cf6")
        
        st.subheader("Performance")
        cache_data = st.checkbox("Enable Data Caching", value=True)
        auto_refresh = st.checkbox("Auto Refresh", value=False)
        
        if auto_refresh:
            refresh_interval = st.slider("Refresh Interval (seconds)", 5, 60, 10)
    
    with col2:
        st.subheader("Export Options")
        
        export_format = st.selectbox("Export Format", ["CSV", "JSON", "Excel", "PDF"])
        include_charts = st.checkbox("Include Charts", value=True)
        
        if st.button("Export Data"):
            st.success(f"Data exported as {export_format}")
        
        st.subheader("About This Demo")
        st.info("""
        This interactive demo showcases various AI and data science capabilities:
        
        - **Data Analysis**: Upload and analyze your datasets
        - **ML Models**: Train and evaluate machine learning models
        - **Visualizations**: Create interactive charts and graphs
        - **Real-time Processing**: See results update in real-time
        
        Navigate back to the portfolio to explore more projects!
        """)

def generate_sample_data():
    """Generate sample data for demonstration"""
    np.random.seed(42)
    
    dates = pd.date_range('2024-01-01', periods=100, freq='D')
    categories = ['A', 'B', 'C']
    
    data = pd.DataFrame({
        'date': dates,
        'value': np.random.randn(100).cumsum() + 100,
        'category': np.random.choice(categories, 100),
        'score': np.random.uniform(0, 100, 100),
        'rating': np.random.uniform(1, 5, 100)
    })
    
    return data

# Footer with portfolio link
def add_footer():
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #64748b; padding: 20px;'>
        <p>🚀 Built with Streamlit | Part of the AI Portfolio Project</p>
        <p>Explore more projects and demos in the main portfolio</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
    add_footer()