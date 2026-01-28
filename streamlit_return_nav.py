"""
Streamlit Return Navigation Component
Add this to your Streamlit apps to enable seamless navigation back to the portfolio
"""

import streamlit as st
import urllib.parse

def add_return_navigation():
    """
    Add a return navigation component to your Streamlit app
    This allows users to seamlessly return to the portfolio
    """
    
    # Get return URL from query parameters
    query_params = st.experimental_get_query_params()
    return_url = query_params.get('return_to', [None])[0]
    source = query_params.get('source', [None])[0]
    
    if return_url and source == 'portfolio':
        # Decode the return URL
        decoded_url = urllib.parse.unquote(return_url)
        
        # Create a floating return button
        st.markdown("""
        <style>
        .return-nav {
            position: fixed;
            top: 20px;
            right: 20px;
            z-index: 999;
            background: linear-gradient(135deg, #6366f1, #8b5cf6);
            border-radius: 50px;
            padding: 12px 20px;
            box-shadow: 0 4px 15px rgba(99, 102, 241, 0.3);
            transition: all 0.3s ease;
        }
        
        .return-nav:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(99, 102, 241, 0.4);
        }
        
        .return-nav a {
            color: white;
            text-decoration: none;
            font-weight: 600;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        
        .return-nav i {
            font-size: 16px;
        }
        
        @media (max-width: 768px) {
            .return-nav {
                top: 10px;
                right: 10px;
                padding: 10px 16px;
                font-size: 14px;
            }
        }
        </style>
        
        <div class="return-nav">
            <a href="{}" target="_self">
                <i class="fas fa-arrow-left"></i>
                Back to Portfolio
            </a>
        </div>
        
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
        """.format(decoded_url), unsafe_allow_html=True)
        
        # Also add a sidebar option
        with st.sidebar:
            st.markdown("---")
            if st.button("🏠 Return to Portfolio", key="return_portfolio"):
                st.markdown(f'<meta http-equiv="refresh" content="0; url={decoded_url}">', unsafe_allow_html=True)

def add_portfolio_branding():
    """
    Add subtle portfolio branding to your Streamlit app
    """
    st.markdown("""
    <style>
    .portfolio-branding {
        position: fixed;
        bottom: 20px;
        left: 20px;
        background: rgba(15, 23, 42, 0.9);
        color: #cbd5e1;
        padding: 8px 12px;
        border-radius: 6px;
        font-size: 12px;
        z-index: 998;
        border: 1px solid rgba(99, 102, 241, 0.2);
    }
    
    .portfolio-branding a {
        color: #6366f1;
        text-decoration: none;
    }
    
    @media (max-width: 768px) {
        .portfolio-branding {
            display: none;
        }
    }
    </style>
    
    <div class="portfolio-branding">
        Powered by <a href="#" target="_blank">AI Portfolio</a>
    </div>
    """, unsafe_allow_html=True)

def create_demo_sidebar():
    """
    Create a demo-specific sidebar with common controls
    """
    with st.sidebar:
        st.markdown("## 🎛️ Demo Controls")
        
        # Common demo controls
        st.markdown("### Settings")
        theme = st.selectbox("Theme", ["Dark", "Light", "Auto"])
        
        st.markdown("### Information")
        st.info("This is an interactive demo. Explore the features and see the results in real-time!")
        
        st.markdown("### Help")
        with st.expander("How to use this demo"):
            st.markdown("""
            1. **Upload Data**: Use the file uploader to add your data
            2. **Adjust Parameters**: Modify settings using the controls
            3. **View Results**: See real-time updates in the main area
            4. **Download**: Export your results when ready
            """)
        
        st.markdown("---")
        st.markdown("**Need help?** Check the documentation or return to the portfolio for more projects.")

# Example usage function
def example_streamlit_app():
    """
    Example of how to use the return navigation in a Streamlit app
    """
    
    # Add return navigation
    add_return_navigation()
    add_portfolio_branding()
    
    # Your app content
    st.title("🚀 Demo Application")
    st.write("This is an example Streamlit app with portfolio integration.")
    
    # Create demo sidebar
    create_demo_sidebar()
    
    # Main content
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Input")
        user_input = st.text_input("Enter some text:")
        if user_input:
            st.write(f"You entered: {user_input}")
    
    with col2:
        st.subheader("Output")
        if user_input:
            st.success(f"Processed: {user_input.upper()}")
        else:
            st.info("Enter text to see the result")

if __name__ == "__main__":
    example_streamlit_app()