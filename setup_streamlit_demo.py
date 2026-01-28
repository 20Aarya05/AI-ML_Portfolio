#!/usr/bin/env python3
"""
Quick Setup Script for Streamlit Demo Integration
Automatically sets up a project for Streamlit deployment with portfolio integration
"""

import os
import sys
import shutil
from pathlib import Path
import argparse

def setup_project_for_streamlit(project_path: str, create_sample: bool = False):
    """
    Setup an existing project for Streamlit deployment
    
    Args:
        project_path: Path to the project directory
        create_sample: Whether to create a sample app if none exists
    """
    
    project_dir = Path(project_path)
    
    if not project_dir.exists():
        print(f"❌ Project directory {project_path} does not exist!")
        return False
    
    print(f"🔧 Setting up Streamlit integration for: {project_path}")
    
    # Copy integration files
    portfolio_dir = Path(__file__).parent
    integration_files = [
        'streamlit_return_nav.py',
        'streamlit_config.py'
    ]
    
    for file_name in integration_files:
        source_file = portfolio_dir / file_name
        dest_file = project_dir / file_name
        
        if source_file.exists():
            shutil.copy2(source_file, dest_file)
            print(f"✅ Copied {file_name}")
        else:
            print(f"⚠️  Warning: {file_name} not found in portfolio directory")
    
    # Check for existing app files
    app_files = list(project_dir.glob("*app*.py")) + list(project_dir.glob("main.py"))
    
    if not app_files and create_sample:
        # Create a basic Streamlit app
        create_basic_app(project_dir)
        print("✅ Created sample app.py")
    elif app_files:
        print(f"✅ Found existing app file: {app_files[0].name}")
    
    # Create or update requirements.txt
    setup_requirements(project_dir)
    
    # Create deployment instructions
    create_deployment_readme(project_dir)
    
    print(f"🚀 Setup complete! Your project is ready for Streamlit deployment.")
    print(f"📖 Check README_STREAMLIT.md for deployment instructions.")
    
    return True

def create_basic_app(project_dir: Path):
    """Create a basic Streamlit app template"""
    
    project_name = project_dir.name.replace('_', ' ').title()
    
    app_content = f'''"""
{project_name} - Interactive Demo
Streamlit application with portfolio integration
"""

import streamlit as st
import pandas as pd
import numpy as np
from streamlit_config import setup_streamlit_page, create_portfolio_header, add_demo_sidebar
from streamlit_return_nav import add_return_navigation, add_portfolio_branding

def main():
    """Main application function"""
    
    # Setup page with portfolio integration
    config = setup_streamlit_page(
        title="{project_name}",
        icon="🚀",
        project_name="{project_name}"
    )
    
    # Add portfolio integration
    add_return_navigation()
    add_portfolio_branding()
    
    # Create header
    create_portfolio_header(
        "{project_name}",
        "Interactive demonstration of project capabilities"
    )
    
    # Add demo sidebar
    add_demo_sidebar(config)
    
    # Main content
    st.subheader("Welcome to {project_name}")
    
    st.write("""
    This is your interactive demo application. Customize this file to showcase your project:
    
    1. **Add your project logic** in the sections below
    2. **Upload data processing** capabilities
    3. **Display results** and visualizations
    4. **Add interactive controls** for user engagement
    """)
    
    # Sample interactive elements
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Input Controls")
        
        # Add your input controls here
        value = st.slider("Sample Parameter", 0, 100, 50)
        option = st.selectbox("Choose Option", ["Option A", "Option B", "Option C"])
        
        # File upload
        uploaded_file = st.file_uploader("Upload Data", type=['csv', 'txt', 'json'])
        
        if uploaded_file:
            st.success("File uploaded successfully!")
    
    with col2:
        st.subheader("📈 Results")
        
        # Display results based on inputs
        st.metric("Selected Value", value)
        st.write(f"Selected Option: {{option}}")
        
        # Sample visualization
        if st.button("Generate Sample Data"):
            data = pd.DataFrame({{
                'x': range(10),
                'y': np.random.randn(10) * value / 10
            }})
            
            st.line_chart(data.set_index('x'))
    
    # Add your project-specific functionality here
    st.subheader("🔧 Project Features")
    
    st.info("""
    **Customize this section with your project features:**
    
    - Replace this placeholder with your actual functionality
    - Add machine learning models, data analysis, or visualizations
    - Include interactive widgets and real-time updates
    - Showcase your project's unique capabilities
    """)
    
    # Footer
    st.markdown("---")
    st.markdown("Built with ❤️ using Streamlit | Integrated with AI Portfolio")

if __name__ == "__main__":
    main()
'''
    
    app_file = project_dir / 'app.py'
    with open(app_file, 'w', encoding='utf-8') as f:
        f.write(app_content)

def setup_requirements(project_dir: Path):
    """Create or update requirements.txt"""
    
    requirements_file = project_dir / 'requirements.txt'
    
    # Basic requirements for Streamlit integration
    basic_requirements = [
        'streamlit>=1.28.0',
        'pandas>=1.5.0',
        'numpy>=1.21.0',
        'plotly>=5.0.0'
    ]
    
    existing_requirements = []
    if requirements_file.exists():
        with open(requirements_file, 'r') as f:
            existing_requirements = [line.strip() for line in f.readlines() if line.strip()]
    
    # Merge requirements (avoid duplicates)
    all_requirements = existing_requirements.copy()
    
    for req in basic_requirements:
        package_name = req.split('>=')[0].split('==')[0]
        if not any(package_name in existing for existing in existing_requirements):
            all_requirements.append(req)
    
    # Write updated requirements
    with open(requirements_file, 'w') as f:
        for req in sorted(all_requirements):
            f.write(f"{req}\\n")
    
    print(f"✅ Updated requirements.txt with {len(all_requirements)} packages")

def create_deployment_readme(project_dir: Path):
    """Create deployment instructions"""
    
    project_name = project_dir.name.replace('_', ' ').title()
    
    readme_content = f'''# {project_name} - Streamlit Deployment

## 🚀 Quick Deployment Guide

Your project is now ready for Streamlit Cloud deployment with portfolio integration!

### 1. Prerequisites

- [x] Streamlit app created (`app.py`)
- [x] Requirements file updated (`requirements.txt`)
- [x] Portfolio integration files copied
- [ ] Code pushed to GitHub repository
- [ ] Streamlit Cloud account created

### 2. Deploy to Streamlit Cloud

1. **Push to GitHub**: Make sure your code is in a GitHub repository
   ```bash
   git add .
   git commit -m "Add Streamlit demo with portfolio integration"
   git push origin main
   ```

2. **Visit Streamlit Cloud**: Go to [share.streamlit.io](https://share.streamlit.io)

3. **Deploy App**:
   - Click "New app"
   - Select your GitHub repository
   - Set main file path: `app.py`
   - Click "Deploy!"

### 3. Test Locally

Run your app locally to test before deployment:

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

Your app will open at `http://localhost:8501`

### 4. Portfolio Integration Features

✅ **Return Navigation**: Users can seamlessly return to the portfolio
✅ **Consistent Styling**: Matches portfolio design theme  
✅ **Mobile Responsive**: Works on all device sizes
✅ **Analytics Ready**: Optional usage tracking
✅ **Error Handling**: Graceful error management

### 5. Customization

Edit `app.py` to add your project-specific features:

- **Data Processing**: Add your analysis logic
- **Machine Learning**: Include model training/prediction
- **Visualizations**: Create interactive charts
- **User Interface**: Design custom layouts

### 6. Advanced Features

#### Custom Styling
```python
# Add custom CSS
st.markdown("""
<style>
.custom-style {{
    background: linear-gradient(135deg, #6366f1, #8b5cf6);
    padding: 1rem;
    border-radius: 8px;
}}
</style>
""", unsafe_allow_html=True)
```

#### Real-time Updates
```python
# Auto-refresh data
if st.checkbox("Auto-refresh"):
    import time
    placeholder = st.empty()
    
    while True:
        with placeholder.container():
            # Your updating content
            display_live_data()
        time.sleep(5)
```

#### Session State
```python
# Persist data across interactions
if 'data' not in st.session_state:
    st.session_state.data = load_initial_data()

# Modify data
if st.button("Process"):
    st.session_state.data = process_data(st.session_state.data)
```

### 7. Troubleshooting

**Common Issues:**

- **Import Errors**: Check `requirements.txt` for missing packages
- **File Not Found**: Ensure integration files are in project directory
- **Styling Issues**: Verify CSS compatibility
- **Return Navigation**: Test with portfolio URL parameters

**Debug Mode:**
```python
# Add debug information
if st.sidebar.checkbox("Debug"):
    st.sidebar.write("Query params:", st.experimental_get_query_params())
    st.sidebar.write("Session state:", dict(st.session_state))
```

### 8. Going Live

Once deployed, your app URL will be:
`https://[username]-[repository-name].streamlit.app`

Update your portfolio configuration to use this URL for the demo link.

### 9. Monitoring

- **Usage Analytics**: Monitor app usage through Streamlit Cloud
- **Performance**: Check app performance and loading times
- **User Feedback**: Collect feedback through the portfolio
- **Updates**: Deploy updates by pushing to GitHub

---

🎉 **Your {project_name} demo is ready to showcase!**

Return to your AI Portfolio to see the integrated demo in action.
'''
    
    readme_file = project_dir / 'README_STREAMLIT.md'
    with open(readme_file, 'w', encoding='utf-8') as f:
        f.write(readme_content)
    
    print("✅ Created deployment instructions (README_STREAMLIT.md)")

def main():
    """Main function"""
    
    parser = argparse.ArgumentParser(description="Setup Streamlit integration for existing projects")
    parser.add_argument("project_path", help="Path to the project directory")
    parser.add_argument("--create-sample", action="store_true", 
                       help="Create a sample app.py if none exists")
    
    args = parser.parse_args()
    
    success = setup_project_for_streamlit(args.project_path, args.create_sample)
    
    if success:
        print("\\n🎉 Setup completed successfully!")
        print("\\n📋 Next steps:")
        print("1. Customize app.py with your project functionality")
        print("2. Test locally: streamlit run app.py")
        print("3. Push to GitHub and deploy to Streamlit Cloud")
        print("4. Update portfolio with your live demo URL")
    else:
        print("\\n❌ Setup failed. Please check the error messages above.")
        sys.exit(1)

if __name__ == "__main__":
    main()