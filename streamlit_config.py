"""
Streamlit Configuration and Utilities
Centralized configuration for Streamlit apps integrated with the AI Portfolio
"""

import streamlit as st
import json
from pathlib import Path
from typing import Dict, Any, Optional

class StreamlitConfig:
    """Configuration manager for Streamlit apps"""
    
    def __init__(self, project_name: str = None):
        self.project_name = project_name or "AI Portfolio Demo"
        self.config = self.load_config()
    
    def load_config(self) -> Dict[str, Any]:
        """Load configuration from portfolio config"""
        try:
            config_path = Path(__file__).parent / "config.json"
            if config_path.exists():
                with open(config_path, 'r') as f:
                    return json.load(f)
        except Exception:
            pass
        
        # Default configuration
        return {
            "portfolio_settings": {
                "github_username": "yourusername",
                "portfolio_url": "http://localhost:8002",
                "theme": {
                    "primary_color": "#6366f1",
                    "secondary_color": "#8b5cf6",
                    "accent_color": "#06b6d4",
                    "background_color": "#0f172a",
                    "text_color": "#f8fafc"
                }
            },
            "streamlit_settings": {
                "show_return_nav": True,
                "show_branding": True,
                "enable_analytics": False,
                "auto_refresh": False
            }
        }
    
    def get_theme_colors(self) -> Dict[str, str]:
        """Get theme colors for consistent styling"""
        return self.config.get("portfolio_settings", {}).get("theme", {})
    
    def get_portfolio_url(self) -> str:
        """Get the portfolio URL for return navigation"""
        return self.config.get("portfolio_settings", {}).get("portfolio_url", "http://localhost:8002")
    
    def should_show_return_nav(self) -> bool:
        """Check if return navigation should be shown"""
        return self.config.get("streamlit_settings", {}).get("show_return_nav", True)
    
    def should_show_branding(self) -> bool:
        """Check if portfolio branding should be shown"""
        return self.config.get("streamlit_settings", {}).get("show_branding", True)

def setup_streamlit_page(
    title: str,
    icon: str = "🤖",
    layout: str = "wide",
    project_name: str = None
):
    """
    Setup Streamlit page with portfolio integration
    
    Args:
        title: Page title
        icon: Page icon
        layout: Page layout ('wide' or 'centered')
        project_name: Name of the project
    """
    
    # Configure page
    st.set_page_config(
        page_title=title,
        page_icon=icon,
        layout=layout,
        initial_sidebar_state="expanded"
    )
    
    # Load configuration
    config = StreamlitConfig(project_name)
    
    # Add custom CSS for portfolio integration
    add_portfolio_styling(config)
    
    return config

def add_portfolio_styling(config: StreamlitConfig):
    """Add custom CSS styling that matches the portfolio theme"""
    
    colors = config.get_theme_colors()
    
    st.markdown(f"""
    <style>
    /* Portfolio Theme Integration */
    .stApp {{
        background: linear-gradient(135deg, {colors.get('background_color', '#0f172a')} 0%, #1e293b 100%);
    }}
    
    .main .block-container {{
        padding-top: 2rem;
        padding-bottom: 2rem;
    }}
    
    /* Custom Headers */
    .portfolio-header {{
        background: linear-gradient(135deg, {colors.get('primary_color', '#6366f1')}, {colors.get('secondary_color', '#8b5cf6')});
        padding: 2rem;
        border-radius: 12px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
    }}
    
    .portfolio-header h1 {{
        margin: 0;
        font-size: 2.5rem;
        font-weight: 700;
    }}
    
    .portfolio-header p {{
        margin: 0.5rem 0 0 0;
        opacity: 0.9;
        font-size: 1.1rem;
    }}
    
    /* Custom Metrics */
    .portfolio-metric {{
        background: rgba(30, 41, 59, 0.8);
        border: 1px solid rgba(99, 102, 241, 0.2);
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        backdrop-filter: blur(10px);
    }}
    
    .portfolio-metric h3 {{
        color: {colors.get('primary_color', '#6366f1')};
        margin: 0 0 0.5rem 0;
        font-size: 2rem;
        font-weight: 700;
    }}
    
    .portfolio-metric p {{
        color: {colors.get('text_color', '#f8fafc')};
        margin: 0;
        opacity: 0.8;
    }}
    
    /* Custom Buttons */
    .stButton > button {{
        background: linear-gradient(135deg, {colors.get('primary_color', '#6366f1')}, {colors.get('secondary_color', '#8b5cf6')});
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(99, 102, 241, 0.3);
    }}
    
    .stButton > button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(99, 102, 241, 0.4);
    }}
    
    /* Sidebar Styling */
    .css-1d391kg {{
        background: rgba(15, 23, 42, 0.95);
        backdrop-filter: blur(10px);
    }}
    
    /* Success/Info/Warning Messages */
    .stSuccess {{
        background: rgba(16, 185, 129, 0.1);
        border: 1px solid rgba(16, 185, 129, 0.3);
        border-radius: 8px;
    }}
    
    .stInfo {{
        background: rgba(6, 182, 212, 0.1);
        border: 1px solid rgba(6, 182, 212, 0.3);
        border-radius: 8px;
    }}
    
    .stWarning {{
        background: rgba(245, 158, 11, 0.1);
        border: 1px solid rgba(245, 158, 11, 0.3);
        border-radius: 8px;
    }}
    
    /* Loading Animation */
    .portfolio-loading {{
        display: flex;
        justify-content: center;
        align-items: center;
        padding: 2rem;
    }}
    
    .loading-spinner {{
        width: 40px;
        height: 40px;
        border: 4px solid rgba(99, 102, 241, 0.2);
        border-left: 4px solid {colors.get('primary_color', '#6366f1')};
        border-radius: 50%;
        animation: spin 1s linear infinite;
    }}
    
    @keyframes spin {{
        0% {{ transform: rotate(0deg); }}
        100% {{ transform: rotate(360deg); }}
    }}
    </style>
    """, unsafe_allow_html=True)

def create_portfolio_header(title: str, description: str = None):
    """Create a styled header that matches the portfolio theme"""
    
    desc_html = f"<p>{description}</p>" if description else ""
    
    st.markdown(f"""
    <div class="portfolio-header">
        <h1>{title}</h1>
        {desc_html}
    </div>
    """, unsafe_allow_html=True)

def create_portfolio_metrics(metrics: Dict[str, Any]):
    """Create styled metrics that match the portfolio theme"""
    
    cols = st.columns(len(metrics))
    
    for i, (label, value) in enumerate(metrics.items()):
        with cols[i]:
            st.markdown(f"""
            <div class="portfolio-metric">
                <h3>{value}</h3>
                <p>{label}</p>
            </div>
            """, unsafe_allow_html=True)

def show_loading_spinner(message: str = "Loading..."):
    """Show a loading spinner with portfolio styling"""
    
    st.markdown(f"""
    <div class="portfolio-loading">
        <div class="loading-spinner"></div>
        <p style="margin-left: 1rem; color: #cbd5e1;">{message}</p>
    </div>
    """, unsafe_allow_html=True)

def add_demo_sidebar(config: StreamlitConfig):
    """Add a standardized demo sidebar"""
    
    with st.sidebar:
        st.markdown("## 🎛️ Demo Controls")
        
        # Theme selector
        st.markdown("### 🎨 Appearance")
        theme_mode = st.selectbox(
            "Theme Mode",
            ["Dark", "Light", "Auto"],
            index=0
        )
        
        # Performance settings
        st.markdown("### ⚡ Performance")
        enable_cache = st.checkbox("Enable Caching", value=True)
        
        if config.config.get("streamlit_settings", {}).get("auto_refresh", False):
            auto_refresh = st.checkbox("Auto Refresh", value=False)
            if auto_refresh:
                refresh_rate = st.slider("Refresh Rate (seconds)", 5, 60, 10)
        
        # Help section
        st.markdown("### ❓ Help")
        with st.expander("How to use this demo"):
            st.markdown("""
            **Getting Started:**
            1. Use the controls above to customize the demo
            2. Upload data or use sample data provided
            3. Adjust parameters to see real-time results
            4. Export or save your results when ready
            
            **Navigation:**
            - Use the "Back to Portfolio" button to return
            - All settings are preserved during your session
            - Mobile-friendly interface available
            """)
        
        # Portfolio link
        st.markdown("---")
        portfolio_url = config.get_portfolio_url()
        st.markdown(f"""
        <div style="text-align: center; padding: 1rem;">
            <a href="{portfolio_url}" target="_self" style="
                display: inline-block;
                background: linear-gradient(135deg, #6366f1, #8b5cf6);
                color: white;
                padding: 0.75rem 1.5rem;
                border-radius: 8px;
                text-decoration: none;
                font-weight: 600;
                transition: all 0.3s ease;
            ">
                🏠 Return to Portfolio
            </a>
        </div>
        """, unsafe_allow_html=True)

def track_demo_analytics(event_name: str, properties: Dict[str, Any] = None):
    """Simple analytics tracking for demo usage"""
    
    if 'analytics' not in st.session_state:
        st.session_state.analytics = []
    
    event = {
        'event': event_name,
        'timestamp': st.session_state.get('start_time', 'unknown'),
        'properties': properties or {}
    }
    
    st.session_state.analytics.append(event)
    
    # Show analytics in debug mode
    if st.sidebar.checkbox("🔍 Debug Mode", value=False):
        st.sidebar.write("Analytics Events:")
        st.sidebar.json(st.session_state.analytics[-5:])  # Show last 5 events

# Example usage function
def example_integrated_app():
    """Example of a fully integrated Streamlit app"""
    
    # Setup page with portfolio integration
    config = setup_streamlit_page(
        title="AI Portfolio Demo",
        icon="🤖",
        project_name="Sample Project"
    )
    
    # Add return navigation
    from streamlit_return_nav import add_return_navigation, add_portfolio_branding
    add_return_navigation()
    add_portfolio_branding()
    
    # Create portfolio-styled header
    create_portfolio_header(
        "Interactive AI Demo",
        "Experience the power of artificial intelligence through this interactive demonstration"
    )
    
    # Add demo sidebar
    add_demo_sidebar(config)
    
    # Track page view
    track_demo_analytics("page_view", {"page": "main"})
    
    # Main content
    tab1, tab2, tab3 = st.tabs(["📊 Analysis", "🤖 Models", "📈 Results"])
    
    with tab1:
        st.subheader("Data Analysis")
        
        # Sample metrics
        create_portfolio_metrics({
            "Total Records": "1,234",
            "Accuracy": "94.5%",
            "Processing Time": "0.3s"
        })
        
        # Sample data upload
        uploaded_file = st.file_uploader("Upload your data", type=['csv', 'json'])
        
        if uploaded_file:
            track_demo_analytics("file_upload", {"file_type": uploaded_file.type})
            st.success("File uploaded successfully!")
    
    with tab2:
        st.subheader("AI Models")
        
        model_type = st.selectbox("Select Model", ["Neural Network", "Random Forest", "SVM"])
        
        if st.button("Train Model"):
            show_loading_spinner("Training model...")
            track_demo_analytics("model_train", {"model_type": model_type})
            # Simulate training time
            import time
            time.sleep(2)
            st.success("Model trained successfully!")
    
    with tab3:
        st.subheader("Results")
        st.info("Results will appear here after running the analysis.")

if __name__ == "__main__":
    example_integrated_app()