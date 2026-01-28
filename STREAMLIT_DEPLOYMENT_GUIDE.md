# 🚀 Streamlit Deployment Guide

This guide shows you how to create live demos for your AI projects that seamlessly integrate with your portfolio.

## 🎯 Overview

The portfolio now supports:

- **Live Streamlit Demos**: Interactive web applications for your projects
- **Seamless Navigation**: Users can travel between portfolio and demos
- **Return Navigation**: Easy way to get back to the portfolio
- **Auto-Detection**: Automatically detects demo-ready projects

## 📋 Prerequisites

1. **GitHub Repository**: Your project should be in a GitHub repository
2. **Streamlit Cloud Account**: Free account at [share.streamlit.io](https://share.streamlit.io)
3. **Python Files**: At least one `.py` file that can run as a Streamlit app

## 🛠️ Step-by-Step Setup

### 1. Prepare Your Streamlit App

Create an `app.py` file in your project directory:

```python
import streamlit as st
from streamlit_return_nav import add_return_navigation, add_portfolio_branding

# Add portfolio integration
add_return_navigation()
add_portfolio_branding()

# Your app content
st.title("My AI Project Demo")
st.write("Welcome to my interactive demo!")

# Your project functionality here...
```

### 2. Add Requirements File

Create a `requirements.txt` file with your dependencies:

```txt
streamlit
pandas
numpy
plotly
scikit-learn
# Add other dependencies your project needs
```

### 3. Copy Portfolio Integration Files

Copy these files to your project directory:

- `streamlit_return_nav.py` (for return navigation)
- `sample_streamlit_app.py` (as a template reference)

### 4. Deploy to Streamlit Cloud

1. **Push to GitHub**: Make sure your code is in a GitHub repository
2. **Visit Streamlit Cloud**: Go to [share.streamlit.io](https://share.streamlit.io)
3. **Connect Repository**: Link your GitHub account and select your repository
4. **Configure App**:
   - Main file path: `app.py` (or your main Python file)
   - Python version: 3.9+ recommended
5. **Deploy**: Click "Deploy!" and wait for your app to build

### 5. Update Portfolio Configuration

The portfolio will automatically detect your demo if:

- Your project has an `app.py` file, OR
- Your project has files with 'streamlit', 'demo', or 'app' in the name, OR
- Your project has a `requirements.txt` file and a main Python file

## 🎨 Customization Options

### Basic App Template

```python
import streamlit as st
from streamlit_return_nav import add_return_navigation

# Portfolio integration
add_return_navigation()

st.title("Project Name - Demo")

# Sidebar controls
with st.sidebar:
    st.header("Controls")
    param1 = st.slider("Parameter 1", 0, 100, 50)
    param2 = st.selectbox("Option", ["A", "B", "C"])

# Main content
col1, col2 = st.columns(2)

with col1:
    st.subheader("Input")
    # Your input widgets

with col2:
    st.subheader("Results")
    # Your results display
```

### ML Model Demo Template

```python
import streamlit as st
import pandas as pd
import numpy as np
from streamlit_return_nav import add_return_navigation

add_return_navigation()

st.title("ML Model Demo")

# File upload
uploaded_file = st.file_uploader("Upload CSV", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.dataframe(df.head())

    if st.button("Run Prediction"):
        # Your ML model code
        predictions = your_model.predict(df)
        st.success("Predictions completed!")
        st.write(predictions)
```

### Data Visualization Demo

```python
import streamlit as st
import plotly.express as px
from streamlit_return_nav import add_return_navigation

add_return_navigation()

st.title("Data Visualization Demo")

# Generate or load data
data = load_your_data()

# Interactive charts
fig = px.scatter(data, x="x", y="y", color="category")
st.plotly_chart(fig, use_container_width=True)
```

## 🔗 Portfolio Integration Features

### Return Navigation

- Automatically detects when users come from the portfolio
- Adds a floating "Back to Portfolio" button
- Preserves the return URL for seamless navigation

### Branding

- Subtle portfolio branding in the corner
- Consistent styling with the main portfolio
- Professional appearance

### Demo Controls

- Standardized sidebar with common controls
- Help sections and usage instructions
- Settings and configuration options

## 📱 Mobile Responsiveness

The integration automatically handles mobile devices:

- Responsive return navigation button
- Mobile-optimized layouts
- Touch-friendly controls

## 🚀 Advanced Features

### Custom Themes

```python
# Add custom styling
st.markdown("""
<style>
.main-header {
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    padding: 2rem;
    border-radius: 10px;
    color: white;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)
```

### Real-time Updates

```python
# Auto-refresh functionality
if st.checkbox("Auto-refresh"):
    import time
    placeholder = st.empty()

    while True:
        with placeholder.container():
            # Your updating content
            st.write(f"Updated at: {time.strftime('%H:%M:%S')}")
        time.sleep(1)
```

### Data Persistence

```python
# Use session state for data persistence
if 'data' not in st.session_state:
    st.session_state.data = load_initial_data()

# Modify data
if st.button("Process Data"):
    st.session_state.data = process_data(st.session_state.data)
```

## 🔧 Troubleshooting

### Common Issues

1. **App won't start**: Check your `requirements.txt` for missing dependencies
2. **Import errors**: Make sure all required files are in your repository
3. **Return navigation not working**: Ensure `streamlit_return_nav.py` is in your project
4. **Styling issues**: Check for conflicting CSS in your app

### Debug Mode

Add debug information to your app:

```python
# Debug mode
if st.sidebar.checkbox("Debug Mode"):
    st.sidebar.write("Query params:", st.experimental_get_query_params())
    st.sidebar.write("Session state:", st.session_state)
```

## 📊 Analytics and Monitoring

Track your demo usage:

```python
# Simple analytics
if 'visit_count' not in st.session_state:
    st.session_state.visit_count = 0

st.session_state.visit_count += 1
st.sidebar.write(f"Visits: {st.session_state.visit_count}")
```

## 🎯 Best Practices

1. **Keep it Simple**: Focus on showcasing your project's core functionality
2. **Add Instructions**: Include clear usage instructions for users
3. **Handle Errors**: Add proper error handling and user feedback
4. **Optimize Performance**: Use caching for expensive operations
5. **Test Thoroughly**: Test your app with different inputs and scenarios

## 📚 Example Projects

Check out these example integrations:

- `sample_streamlit_app.py` - Complete demo template
- ML model showcase with interactive parameters
- Data visualization dashboard
- Computer vision demo with image upload

## 🆘 Support

If you need help:

1. Check the Streamlit documentation: [docs.streamlit.io](https://docs.streamlit.io)
2. Review the sample templates in this portfolio
3. Test locally first: `streamlit run app.py`
4. Check the browser console for JavaScript errors

## 🚀 Deployment Checklist

- [ ] `app.py` file created
- [ ] `requirements.txt` with all dependencies
- [ ] `streamlit_return_nav.py` copied to project
- [ ] Code pushed to GitHub
- [ ] Streamlit Cloud app deployed
- [ ] Return navigation tested
- [ ] Mobile responsiveness verified
- [ ] Portfolio integration confirmed

Your live demo is now ready to showcase your AI projects to the world! 🎉
