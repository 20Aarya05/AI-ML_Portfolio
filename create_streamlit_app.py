#!/usr/bin/env python3
"""
Streamlit App Generator for AI Portfolio
Quickly create Streamlit apps that integrate seamlessly with your portfolio
"""

import os
import sys
from pathlib import Path
import argparse
from typing import Dict, List

class StreamlitAppGenerator:
    """Generate Streamlit apps with portfolio integration"""
    
    def __init__(self):
        self.templates = {
            'basic': self.get_basic_template(),
            'ml': self.get_ml_template(),
            'cv': self.get_computer_vision_template(),
            'nlp': self.get_nlp_template(),
            'dashboard': self.get_dashboard_template()
        }
        
        self.requirements = {
            'basic': ['streamlit', 'pandas', 'numpy', 'plotly'],
            'ml': ['streamlit', 'pandas', 'numpy', 'scikit-learn', 'plotly', 'seaborn'],
            'cv': ['streamlit', 'opencv-python', 'pillow', 'numpy', 'matplotlib'],
            'nlp': ['streamlit', 'pandas', 'numpy', 'nltk', 'textblob', 'wordcloud'],
            'dashboard': ['streamlit', 'pandas', 'numpy', 'plotly', 'seaborn', 'altair']
        }
    
    def create_app(self, project_path: str, app_type: str, project_name: str):
        """Create a new Streamlit app"""
        
        project_dir = Path(project_path)
        project_dir.mkdir(exist_ok=True)
        
        # Create app.py
        app_content = self.templates[app_type].format(
            project_name=project_name,
            project_path=project_path
        )
        
        app_file = project_dir / 'app.py'
        with open(app_file, 'w', encoding='utf-8') as f:
            f.write(app_content)
        
        # Create requirements.txt
        requirements_content = '\n'.join(self.requirements[app_type])
        requirements_file = project_dir / 'requirements.txt'
        with open(requirements_file, 'w', encoding='utf-8') as f:
            f.write(requirements_content)
        
        # Copy integration files
        self.copy_integration_files(project_dir)
        
        # Create README
        self.create_readme(project_dir, project_name, app_type)
        
        print(f"✅ Streamlit app created successfully!")
        print(f"📁 Location: {project_dir.absolute()}")
        print(f"🚀 Run with: streamlit run {app_file}")
        print(f"🌐 Deploy to: https://share.streamlit.io")
    
    def copy_integration_files(self, project_dir: Path):
        """Copy portfolio integration files"""
        
        portfolio_dir = Path(__file__).parent
        
        # Copy streamlit integration files
        files_to_copy = [
            'streamlit_return_nav.py',
            'streamlit_config.py'
        ]
        
        for file_name in files_to_copy:
            source_file = portfolio_dir / file_name
            if source_file.exists():
                dest_file = project_dir / file_name
                dest_file.write_text(source_file.read_text(encoding='utf-8'), encoding='utf-8')
    
    def create_readme(self, project_dir: Path, project_name: str, app_type: str):
        """Create a README file for the project"""
        
        readme_content = f"""# {project_name}

## 🚀 Live Demo

This is an interactive Streamlit application that showcases {project_name}.

### Features

- Interactive web interface
- Real-time data processing
- Portfolio integration
- Mobile-responsive design

### Running Locally

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the app:
   ```bash
   streamlit run app.py
   ```

3. Open your browser to `http://localhost:8501`

### Deployment

Deploy to Streamlit Cloud:

1. Push this repository to GitHub
2. Visit [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repository
4. Deploy with `app.py` as the main file

### Portfolio Integration

This app includes seamless integration with the AI Portfolio:

- **Return Navigation**: Users can easily return to the main portfolio
- **Consistent Styling**: Matches the portfolio's design theme
- **Analytics Tracking**: Optional usage analytics
- **Mobile Support**: Responsive design for all devices

### App Type: {app_type.title()}

{self.get_app_type_description(app_type)}

## 🛠️ Customization

Modify `app.py` to add your specific functionality:

- Update the title and description
- Add your data processing logic
- Customize the user interface
- Add additional features

## 📊 Analytics

The app includes optional analytics tracking to understand usage patterns.

## 🎨 Styling

The app uses the portfolio's color scheme and styling for consistency.

## 📱 Mobile Support

The interface is optimized for mobile devices with responsive design.

---

Built with ❤️ using Streamlit and integrated with AI Portfolio
"""
        
        readme_file = project_dir / 'README.md'
        with open(readme_file, 'w', encoding='utf-8') as f:
            f.write(readme_content)
    
    def get_app_type_description(self, app_type: str) -> str:
        """Get description for app type"""
        descriptions = {
            'basic': "A simple interactive application with basic controls and data display.",
            'ml': "Machine learning demonstration with model training, evaluation, and prediction capabilities.",
            'cv': "Computer vision application with image processing and analysis features.",
            'nlp': "Natural language processing demo with text analysis and visualization.",
            'dashboard': "Data dashboard with interactive charts, metrics, and analytics."
        }
        return descriptions.get(app_type, "Custom application template.")
    
    def get_basic_template(self) -> str:
        return '''"""
{project_name} - Interactive Demo
Built with Streamlit and integrated with AI Portfolio
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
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
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Input")
        
        # Sample controls
        value = st.slider("Select a value", 0, 100, 50)
        option = st.selectbox("Choose option", ["Option A", "Option B", "Option C"])
        
        # File upload
        uploaded_file = st.file_uploader("Upload a file", type=['csv', 'txt'])
        
        if uploaded_file:
            st.success("File uploaded successfully!")
    
    with col2:
        st.subheader("📈 Output")
        
        # Display results
        st.metric("Selected Value", value)
        st.write(f"Selected Option: {{option}}")
        
        # Sample chart
        data = pd.DataFrame({{
            'x': range(10),
            'y': np.random.randn(10) * value / 10
        }})
        
        fig = px.line(data, x='x', y='y', title='Sample Visualization')
        st.plotly_chart(fig, use_container_width=True)
    
    # Additional features
    st.subheader("🔧 Features")
    
    if st.button("Run Analysis"):
        with st.spinner("Processing..."):
            import time
            time.sleep(2)
            st.success("Analysis completed!")
            
            # Show results
            results = pd.DataFrame({{
                'Metric': ['Accuracy', 'Precision', 'Recall'],
                'Value': [0.95, 0.92, 0.88]
            }})
            st.dataframe(results)

if __name__ == "__main__":
    main()
'''
    
    def get_ml_template(self) -> str:
        return '''"""
{project_name} - ML Model Demo
Machine Learning demonstration with interactive model training and evaluation
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from streamlit_config import setup_streamlit_page, create_portfolio_header, create_portfolio_metrics, add_demo_sidebar
from streamlit_return_nav import add_return_navigation, add_portfolio_branding

def main():
    """Main ML demo application"""
    
    # Setup page
    config = setup_streamlit_page(
        title="{project_name} - ML Demo",
        icon="🤖",
        project_name="{project_name}"
    )
    
    # Add portfolio integration
    add_return_navigation()
    add_portfolio_branding()
    
    # Create header
    create_portfolio_header(
        "{project_name} - ML Demo",
        "Interactive machine learning model training and evaluation"
    )
    
    # Add demo sidebar
    add_demo_sidebar(config)
    
    # Main content tabs
    tab1, tab2, tab3 = st.tabs(["📊 Data", "🤖 Model", "📈 Results"])
    
    with tab1:
        st.subheader("Dataset")
        
        # Data upload or generation
        col1, col2 = st.columns([1, 2])
        
        with col1:
            data_source = st.radio("Data Source", ["Upload File", "Generate Sample"])
            
            if data_source == "Upload File":
                uploaded_file = st.file_uploader("Upload CSV", type="csv")
                if uploaded_file:
                    data = pd.read_csv(uploaded_file)
                    st.session_state['data'] = data
            else:
                if st.button("Generate Sample Data"):
                    data = generate_sample_data()
                    st.session_state['data'] = data
        
        with col2:
            if 'data' in st.session_state:
                data = st.session_state['data']
                st.dataframe(data.head())
                
                # Data statistics
                create_portfolio_metrics({{
                    "Rows": len(data),
                    "Features": len(data.columns) - 1,
                    "Classes": data.iloc[:, -1].nunique() if len(data.columns) > 1 else "N/A"
                }})
    
    with tab2:
        st.subheader("Model Training")
        
        if 'data' in st.session_state:
            data = st.session_state['data']
            
            col1, col2 = st.columns([1, 2])
            
            with col1:
                st.write("**Model Parameters**")
                n_estimators = st.slider("Number of Trees", 10, 200, 100)
                max_depth = st.slider("Max Depth", 1, 20, 10)
                test_size = st.slider("Test Size", 0.1, 0.5, 0.2)
                
                if st.button("Train Model", type="primary"):
                    model, metrics = train_model(data, n_estimators, max_depth, test_size)
                    st.session_state['model'] = model
                    st.session_state['metrics'] = metrics
            
            with col2:
                if 'metrics' in st.session_state:
                    metrics = st.session_state['metrics']
                    
                    st.write("**Training Results**")
                    create_portfolio_metrics({{
                        "Accuracy": f"{{metrics['accuracy']:.3f}}",
                        "Train Score": f"{{metrics['train_score']:.3f}}",
                        "Test Score": f"{{metrics['test_score']:.3f}}"
                    }})
                    
                    # Feature importance
                    if 'feature_importance' in metrics:
                        fig = px.bar(
                            x=metrics['feature_importance'],
                            y=metrics['feature_names'],
                            orientation='h',
                            title='Feature Importance'
                        )
                        st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Please load data first in the Data tab.")
    
    with tab3:
        st.subheader("Model Evaluation")
        
        if 'model' in st.session_state and 'metrics' in st.session_state:
            metrics = st.session_state['metrics']
            
            # Classification report
            st.write("**Classification Report**")
            st.text(metrics['classification_report'])
            
            # Confusion matrix
            if 'confusion_matrix' in metrics:
                fig = px.imshow(
                    metrics['confusion_matrix'],
                    title='Confusion Matrix',
                    color_continuous_scale='Blues'
                )
                st.plotly_chart(fig, use_container_width=True)
            
            # Prediction interface
            st.write("**Make Predictions**")
            st.info("Upload new data or adjust parameters to make predictions")
            
        else:
            st.info("Please train a model first in the Model tab.")

def generate_sample_data():
    """Generate sample dataset for demonstration"""
    np.random.seed(42)
    n_samples = 1000
    
    # Generate features
    X = np.random.randn(n_samples, 4)
    # Generate target based on features
    y = (X[:, 0] + X[:, 1] - X[:, 2] + np.random.randn(n_samples) * 0.1 > 0).astype(int)
    
    df = pd.DataFrame(X, columns=['Feature_1', 'Feature_2', 'Feature_3', 'Feature_4'])
    df['Target'] = y
    
    return df

def train_model(data, n_estimators, max_depth, test_size):
    """Train machine learning model"""
    
    # Prepare data
    X = data.iloc[:, :-1]
    y = data.iloc[:, -1]
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=42
    )
    
    # Train model
    model = RandomForestClassifier(
        n_estimators=n_estimators,
        max_depth=max_depth,
        random_state=42
    )
    model.fit(X_train, y_train)
    
    # Evaluate
    train_score = model.score(X_train, y_train)
    test_score = model.score(X_test, y_test)
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    # Metrics
    metrics = {{
        'accuracy': accuracy,
        'train_score': train_score,
        'test_score': test_score,
        'classification_report': classification_report(y_test, y_pred),
        'feature_importance': model.feature_importances_,
        'feature_names': X.columns.tolist()
    }}
    
    return model, metrics

if __name__ == "__main__":
    main()
'''
    
    def get_computer_vision_template(self) -> str:
        return '''"""
{project_name} - Computer Vision Demo
Interactive computer vision application with image processing capabilities
"""

import streamlit as st
import cv2
import numpy as np
from PIL import Image
import plotly.express as px
from streamlit_config import setup_streamlit_page, create_portfolio_header, add_demo_sidebar
from streamlit_return_nav import add_return_navigation, add_portfolio_branding

def main():
    """Main computer vision demo"""
    
    # Setup page
    config = setup_streamlit_page(
        title="{project_name} - CV Demo",
        icon="👁️",
        project_name="{project_name}"
    )
    
    # Add portfolio integration
    add_return_navigation()
    add_portfolio_branding()
    
    # Create header
    create_portfolio_header(
        "{project_name} - Computer Vision",
        "Interactive image processing and computer vision demonstration"
    )
    
    # Add demo sidebar
    add_demo_sidebar(config)
    
    # Main content
    tab1, tab2, tab3 = st.tabs(["📷 Upload", "🔧 Process", "📊 Analysis"])
    
    with tab1:
        st.subheader("Image Upload")
        
        uploaded_file = st.file_uploader(
            "Choose an image...", 
            type=['jpg', 'jpeg', 'png', 'bmp']
        )
        
        if uploaded_file is not None:
            # Load and display image
            image = Image.open(uploaded_file)
            st.session_state['original_image'] = image
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Original Image**")
                st.image(image, use_column_width=True)
            
            with col2:
                st.write("**Image Information**")
                st.write(f"Size: {{image.size[0]} x {{image.size[1]}}")
                st.write(f"Mode: {{image.mode}}")
                st.write(f"Format: {{image.format}}")
    
    with tab2:
        st.subheader("Image Processing")
        
        if 'original_image' in st.session_state:
            image = st.session_state['original_image']
            
            # Processing options
            col1, col2 = st.columns([1, 2])
            
            with col1:
                st.write("**Processing Options**")
                
                # Filters
                apply_blur = st.checkbox("Gaussian Blur")
                if apply_blur:
                    blur_strength = st.slider("Blur Strength", 1, 15, 5)
                
                apply_edge = st.checkbox("Edge Detection")
                apply_grayscale = st.checkbox("Grayscale")
                
                # Color adjustments
                brightness = st.slider("Brightness", -100, 100, 0)
                contrast = st.slider("Contrast", 0.5, 3.0, 1.0)
            
            with col2:
                # Apply processing
                processed_image = process_image(
                    image, apply_blur, blur_strength if apply_blur else 0,
                    apply_edge, apply_grayscale, brightness, contrast
                )
                
                st.write("**Processed Image**")
                st.image(processed_image, use_column_width=True)
                
                st.session_state['processed_image'] = processed_image
        else:
            st.info("Please upload an image first.")
    
    with tab3:
        st.subheader("Image Analysis")
        
        if 'processed_image' in st.session_state:
            image = st.session_state['processed_image']
            
            # Convert to numpy array for analysis
            img_array = np.array(image)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Color Histogram**")
                
                if len(img_array.shape) == 3:  # Color image
                    # RGB histogram
                    fig = create_color_histogram(img_array)
                    st.plotly_chart(fig, use_container_width=True)
                else:  # Grayscale
                    fig = create_grayscale_histogram(img_array)
                    st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.write("**Image Statistics**")
                
                stats = calculate_image_stats(img_array)
                
                for stat_name, stat_value in stats.items():
                    st.metric(stat_name, f"{{stat_value:.2f}}")
        else:
            st.info("Please process an image first.")

def process_image(image, apply_blur, blur_strength, apply_edge, apply_grayscale, brightness, contrast):
    """Apply image processing operations"""
    
    # Convert PIL to OpenCV format
    img_array = np.array(image)
    
    # Apply brightness and contrast
    img_array = cv2.convertScaleAbs(img_array, alpha=contrast, beta=brightness)
    
    # Apply grayscale
    if apply_grayscale and len(img_array.shape) == 3:
        img_array = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    
    # Apply blur
    if apply_blur:
        if len(img_array.shape) == 3:
            img_array = cv2.GaussianBlur(img_array, (blur_strength*2+1, blur_strength*2+1), 0)
        else:
            img_array = cv2.GaussianBlur(img_array, (blur_strength*2+1, blur_strength*2+1), 0)
    
    # Apply edge detection
    if apply_edge:
        if len(img_array.shape) == 3:
            gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
            edges = cv2.Canny(gray, 100, 200)
            img_array = edges
        else:
            img_array = cv2.Canny(img_array, 100, 200)
    
    # Convert back to PIL
    return Image.fromarray(img_array)

def create_color_histogram(img_array):
    """Create color histogram"""
    
    colors = ['red', 'green', 'blue']
    fig = px.histogram()
    
    for i, color in enumerate(colors):
        hist, bins = np.histogram(img_array[:, :, i].flatten(), bins=50)
        fig.add_bar(x=bins[:-1], y=hist, name=color.title(), opacity=0.7)
    
    fig.update_layout(
        title="RGB Color Histogram",
        xaxis_title="Pixel Intensity",
        yaxis_title="Frequency"
    )
    
    return fig

def create_grayscale_histogram(img_array):
    """Create grayscale histogram"""
    
    hist, bins = np.histogram(img_array.flatten(), bins=50)
    
    fig = px.bar(x=bins[:-1], y=hist, title="Grayscale Histogram")
    fig.update_layout(
        xaxis_title="Pixel Intensity",
        yaxis_title="Frequency"
    )
    
    return fig

def calculate_image_stats(img_array):
    """Calculate image statistics"""
    
    stats = {{}}
    
    if len(img_array.shape) == 3:  # Color image
        stats['Mean Red'] = np.mean(img_array[:, :, 0])
        stats['Mean Green'] = np.mean(img_array[:, :, 1])
        stats['Mean Blue'] = np.mean(img_array[:, :, 2])
        stats['Std Dev'] = np.std(img_array)
    else:  # Grayscale
        stats['Mean Intensity'] = np.mean(img_array)
        stats['Std Dev'] = np.std(img_array)
        stats['Min Value'] = np.min(img_array)
        stats['Max Value'] = np.max(img_array)
    
    return stats

if __name__ == "__main__":
    main()
'''
    
    def get_nlp_template(self) -> str:
        return '''"""
{project_name} - NLP Demo
Natural Language Processing demonstration with text analysis capabilities
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from textblob import TextBlob
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from streamlit_config import setup_streamlit_page, create_portfolio_header, create_portfolio_metrics, add_demo_sidebar
from streamlit_return_nav import add_return_navigation, add_portfolio_branding

def main():
    """Main NLP demo application"""
    
    # Setup page
    config = setup_streamlit_page(
        title="{project_name} - NLP Demo",
        icon="💬",
        project_name="{project_name}"
    )
    
    # Add portfolio integration
    add_return_navigation()
    add_portfolio_branding()
    
    # Create header
    create_portfolio_header(
        "{project_name} - NLP Demo",
        "Interactive natural language processing and text analysis"
    )
    
    # Add demo sidebar
    add_demo_sidebar(config)
    
    # Main content tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📝 Input", "🔍 Analysis", "☁️ Word Cloud", "📊 Insights"])
    
    with tab1:
        st.subheader("Text Input")
        
        # Text input options
        input_method = st.radio("Input Method", ["Type Text", "Upload File", "Sample Text"])
        
        if input_method == "Type Text":
            text = st.text_area("Enter your text:", height=200, placeholder="Type or paste your text here...")
        elif input_method == "Upload File":
            uploaded_file = st.file_uploader("Upload text file", type=['txt'])
            if uploaded_file:
                text = uploaded_file.read().decode('utf-8')
                st.text_area("Uploaded text:", value=text, height=200)
            else:
                text = ""
        else:  # Sample text
            sample_texts = {{
                "Product Review": "This product is absolutely amazing! The quality is outstanding and the customer service was excellent. I would definitely recommend this to anyone looking for a reliable solution. The delivery was fast and the packaging was perfect.",
                "News Article": "Scientists have made a breakthrough discovery in renewable energy technology. The new solar panel design increases efficiency by 40% while reducing manufacturing costs. This innovation could revolutionize the clean energy industry.",
                "Social Media": "Just had the best coffee ever at the new cafe downtown! ☕ The atmosphere is cozy and the staff is super friendly. Definitely coming back tomorrow! #coffee #local #amazing"
            }}
            
            selected_sample = st.selectbox("Choose sample text:", list(sample_texts.keys()))
            text = sample_texts[selected_sample]
            st.text_area("Sample text:", value=text, height=200)
        
        if text:
            st.session_state['text'] = text
            st.success(f"Text loaded! Length: {{len(text)}} characters")
    
    with tab2:
        st.subheader("Text Analysis")
        
        if 'text' in st.session_state:
            text = st.session_state['text']
            
            # Perform analysis
            analysis = analyze_text(text)
            
            # Display metrics
            create_portfolio_metrics({{
                "Words": analysis['word_count'],
                "Sentences": analysis['sentence_count'],
                "Sentiment": f"{{analysis['sentiment']:.2f}}",
                "Subjectivity": f"{{analysis['subjectivity']:.2f}}"
            }})
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Sentiment Analysis**")
                sentiment_color = "green" if analysis['sentiment'] > 0 else "red" if analysis['sentiment'] < 0 else "gray"
                sentiment_label = "Positive" if analysis['sentiment'] > 0 else "Negative" if analysis['sentiment'] < 0 else "Neutral"
                
                st.markdown(f"<h3 style='color: {{sentiment_color}};'>{{sentiment_label}}</h3>", unsafe_allow_html=True)
                st.write(f"Polarity: {{analysis['sentiment']:.3f}} (-1 to 1)")
                st.write(f"Subjectivity: {{analysis['subjectivity']:.3f}} (0 to 1)")
            
            with col2:
                st.write("**Text Statistics**")
                st.write(f"Characters: {{analysis['char_count']}}")
                st.write(f"Words: {{analysis['word_count']}}")
                st.write(f"Sentences: {{analysis['sentence_count']}}")
                st.write(f"Avg words per sentence: {{analysis['avg_words_per_sentence']:.1f}}")
            
            # Most common words
            st.write("**Most Common Words**")
            common_words_df = pd.DataFrame(analysis['common_words'], columns=['Word', 'Frequency'])
            fig = px.bar(common_words_df, x='Word', y='Frequency', title='Top 10 Most Common Words')
            st.plotly_chart(fig, use_container_width=True)
            
        else:
            st.info("Please enter text in the Input tab.")
    
    with tab3:
        st.subheader("Word Cloud")
        
        if 'text' in st.session_state:
            text = st.session_state['text']
            
            col1, col2 = st.columns([1, 2])
            
            with col1:
                st.write("**Word Cloud Settings**")
                max_words = st.slider("Max Words", 50, 200, 100)
                colormap = st.selectbox("Color Scheme", ['viridis', 'plasma', 'inferno', 'magma', 'Blues', 'Reds'])
                background_color = st.selectbox("Background", ['white', 'black'])
            
            with col2:
                # Generate word cloud
                wordcloud = WordCloud(
                    max_words=max_words,
                    colormap=colormap,
                    background_color=background_color,
                    width=800,
                    height=400
                ).generate(text)
                
                # Display word cloud
                fig, ax = plt.subplots(figsize=(10, 5))
                ax.imshow(wordcloud, interpolation='bilinear')
                ax.axis('off')
                st.pyplot(fig)
        else:
            st.info("Please enter text in the Input tab.")
    
    with tab4:
        st.subheader("Advanced Insights")
        
        if 'text' in st.session_state:
            text = st.session_state['text']
            
            # Advanced analysis
            insights = get_advanced_insights(text)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Readability Analysis**")
                st.metric("Reading Level", insights['reading_level'])
                st.metric("Complexity Score", f"{{insights['complexity']:.2f}}")
                
                st.write("**Language Features**")
                st.write(f"Unique words: {{insights['unique_words']}}")
                st.write(f"Vocabulary richness: {{insights['vocabulary_richness']:.2f}}")
            
            with col2:
                st.write("**Sentence Analysis**")
                sentence_lengths = insights['sentence_lengths']
                
                fig = px.histogram(
                    x=sentence_lengths,
                    title='Sentence Length Distribution',
                    labels={{'x': 'Words per Sentence', 'y': 'Frequency'}}
                )
                st.plotly_chart(fig, use_container_width=True)
            
            # Key phrases
            st.write("**Key Phrases**")
            key_phrases = insights['key_phrases']
            
            phrase_cols = st.columns(3)
            for i, phrase in enumerate(key_phrases[:6]):
                with phrase_cols[i % 3]:
                    st.info(phrase)
        else:
            st.info("Please enter text in the Input tab.")

def analyze_text(text):
    """Perform basic text analysis"""
    
    blob = TextBlob(text)
    
    # Basic statistics
    words = blob.words
    sentences = blob.sentences
    
    # Word frequency
    word_freq = {{}}
    for word in words:
        word_lower = word.lower()
        if len(word_lower) > 2:  # Skip short words
            word_freq[word_lower] = word_freq.get(word_lower, 0) + 1
    
    common_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:10]
    
    return {{
        'char_count': len(text),
        'word_count': len(words),
        'sentence_count': len(sentences),
        'avg_words_per_sentence': len(words) / len(sentences) if sentences else 0,
        'sentiment': blob.sentiment.polarity,
        'subjectivity': blob.sentiment.subjectivity,
        'common_words': common_words
    }}

def get_advanced_insights(text):
    """Get advanced text insights"""
    
    blob = TextBlob(text)
    words = blob.words
    sentences = blob.sentences
    
    # Sentence lengths
    sentence_lengths = [len(sentence.words) for sentence in sentences]
    
    # Unique words
    unique_words = len(set(word.lower() for word in words))
    vocabulary_richness = unique_words / len(words) if words else 0
    
    # Reading level (simplified)
    avg_sentence_length = np.mean(sentence_lengths) if sentence_lengths else 0
    complexity = avg_sentence_length * vocabulary_richness
    
    if complexity < 5:
        reading_level = "Elementary"
    elif complexity < 10:
        reading_level = "Middle School"
    elif complexity < 15:
        reading_level = "High School"
    else:
        reading_level = "College"
    
    # Key phrases (simplified - just noun phrases)
    key_phrases = [str(phrase) for phrase in blob.noun_phrases[:10]]
    
    return {{
        'sentence_lengths': sentence_lengths,
        'unique_words': unique_words,
        'vocabulary_richness': vocabulary_richness,
        'complexity': complexity,
        'reading_level': reading_level,
        'key_phrases': key_phrases
    }}

if __name__ == "__main__":
    main()
'''
    
    def get_dashboard_template(self) -> str:
        return '''"""
{project_name} - Interactive Dashboard
Data visualization dashboard with real-time analytics and insights
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
from streamlit_config import setup_streamlit_page, create_portfolio_header, create_portfolio_metrics, add_demo_sidebar
from streamlit_return_nav import add_return_navigation, add_portfolio_branding

def main():
    """Main dashboard application"""
    
    # Setup page
    config = setup_streamlit_page(
        title="{project_name} - Dashboard",
        icon="📊",
        project_name="{project_name}"
    )
    
    # Add portfolio integration
    add_return_navigation()
    add_portfolio_branding()
    
    # Create header
    create_portfolio_header(
        "{project_name} - Analytics Dashboard",
        "Interactive data visualization and real-time analytics"
    )
    
    # Add demo sidebar
    add_demo_sidebar(config)
    
    # Generate or load data
    if 'dashboard_data' not in st.session_state:
        st.session_state['dashboard_data'] = generate_dashboard_data()
    
    data = st.session_state['dashboard_data']
    
    # Main dashboard content
    display_kpi_metrics(data)
    
    # Dashboard tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📈 Overview", "📊 Analytics", "🔍 Deep Dive", "⚙️ Settings"])
    
    with tab1:
        display_overview_dashboard(data)
    
    with tab2:
        display_analytics_dashboard(data)
    
    with tab3:
        display_deep_dive_dashboard(data)
    
    with tab4:
        display_settings_dashboard()

def generate_dashboard_data():
    """Generate sample dashboard data"""
    
    # Set random seed for reproducible data
    np.random.seed(42)
    
    # Generate time series data
    dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
    
    # Generate multiple metrics
    base_trend = np.linspace(100, 150, len(dates))
    seasonal = 10 * np.sin(2 * np.pi * np.arange(len(dates)) / 365.25)
    noise = np.random.normal(0, 5, len(dates))
    
    data = pd.DataFrame({{
        'date': dates,
        'revenue': base_trend + seasonal + noise,
        'users': np.random.poisson(1000, len(dates)),
        'conversion_rate': np.random.beta(2, 8, len(dates)),
        'category': np.random.choice(['A', 'B', 'C', 'D'], len(dates)),
        'region': np.random.choice(['North', 'South', 'East', 'West'], len(dates))
    }})
    
    # Add some derived metrics
    data['profit'] = data['revenue'] * (0.2 + np.random.normal(0, 0.05, len(data)))
    data['cost'] = data['revenue'] - data['profit']
    
    return data

def display_kpi_metrics(data):
    """Display key performance indicators"""
    
    # Calculate KPIs
    total_revenue = data['revenue'].sum()
    total_users = data['users'].sum()
    avg_conversion = data['conversion_rate'].mean()
    profit_margin = (data['profit'].sum() / data['revenue'].sum()) * 100
    
    # Display metrics
    create_portfolio_metrics({{
        "Total Revenue": f"${{total_revenue:,.0f}}",
        "Total Users": f"{{total_users:,}}",
        "Avg Conversion": f"{{avg_conversion:.1%}}",
        "Profit Margin": f"{{profit_margin:.1f}}%"
    }})

def display_overview_dashboard(data):
    """Display overview dashboard"""
    
    st.subheader("📈 Performance Overview")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Revenue trend
        fig_revenue = px.line(
            data, x='date', y='revenue',
            title='Revenue Trend Over Time',
            labels={{'revenue': 'Revenue ($)', 'date': 'Date'}}
        )
        fig_revenue.update_layout(showlegend=False)
        st.plotly_chart(fig_revenue, use_container_width=True)
        
        # Category breakdown
        category_data = data.groupby('category')['revenue'].sum().reset_index()
        fig_category = px.pie(
            category_data, values='revenue', names='category',
            title='Revenue by Category'
        )
        st.plotly_chart(fig_category, use_container_width=True)
    
    with col2:
        # Users trend
        fig_users = px.line(
            data, x='date', y='users',
            title='Daily Active Users',
            labels={{'users': 'Users', 'date': 'Date'}}
        )
        fig_users.update_layout(showlegend=False)
        st.plotly_chart(fig_users, use_container_width=True)
        
        # Regional performance
        region_data = data.groupby('region').agg({{
            'revenue': 'sum',
            'users': 'sum'
        }}).reset_index()
        
        fig_region = px.bar(
            region_data, x='region', y='revenue',
            title='Revenue by Region',
            labels={{'revenue': 'Revenue ($)', 'region': 'Region'}}
        )
        st.plotly_chart(fig_region, use_container_width=True)

def display_analytics_dashboard(data):
    """Display detailed analytics"""
    
    st.subheader("📊 Detailed Analytics")
    
    # Time period selector
    col1, col2, col3 = st.columns(3)
    
    with col1:
        start_date = st.date_input("Start Date", data['date'].min())
    with col2:
        end_date = st.date_input("End Date", data['date'].max())
    with col3:
        metric = st.selectbox("Metric", ['revenue', 'users', 'conversion_rate', 'profit'])
    
    # Filter data
    filtered_data = data[
        (data['date'] >= pd.to_datetime(start_date)) &
        (data['date'] <= pd.to_datetime(end_date))
    ]
    
    # Main chart
    fig_main = px.line(
        filtered_data, x='date', y=metric,
        title=f'{{metric.title()}} Trend',
        labels={{metric: metric.title(), 'date': 'Date'}}
    )
    st.plotly_chart(fig_main, use_container_width=True)
    
    # Correlation analysis
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Correlation Matrix**")
        numeric_cols = ['revenue', 'users', 'conversion_rate', 'profit']
        corr_matrix = filtered_data[numeric_cols].corr()
        
        fig_corr = px.imshow(
            corr_matrix,
            title='Metric Correlations',
            color_continuous_scale='RdBu',
            aspect='auto'
        )
        st.plotly_chart(fig_corr, use_container_width=True)
    
    with col2:
        st.write("**Distribution Analysis**")
        fig_dist = px.histogram(
            filtered_data, x=metric,
            title=f'{{metric.title()}} Distribution',
            nbins=30
        )
        st.plotly_chart(fig_dist, use_container_width=True)

def display_deep_dive_dashboard(data):
    """Display deep dive analysis"""
    
    st.subheader("🔍 Deep Dive Analysis")
    
    # Advanced filtering
    col1, col2 = st.columns(2)
    
    with col1:
        selected_categories = st.multiselect(
            "Categories", 
            data['category'].unique(),
            default=data['category'].unique()
        )
    
    with col2:
        selected_regions = st.multiselect(
            "Regions",
            data['region'].unique(),
            default=data['region'].unique()
        )
    
    # Filter data
    filtered_data = data[
        (data['category'].isin(selected_categories)) &
        (data['region'].isin(selected_regions))
    ]
    
    # Advanced visualizations
    col1, col2 = st.columns(2)
    
    with col1:
        # Scatter plot
        fig_scatter = px.scatter(
            filtered_data, x='users', y='revenue',
            color='category', size='conversion_rate',
            title='Users vs Revenue (sized by conversion rate)',
            hover_data=['region', 'date']
        )
        st.plotly_chart(fig_scatter, use_container_width=True)
    
    with col2:
        # Box plot
        fig_box = px.box(
            filtered_data, x='category', y='revenue',
            title='Revenue Distribution by Category'
        )
        st.plotly_chart(fig_box, use_container_width=True)
    
    # Heatmap
    st.write("**Performance Heatmap**")
    
    # Create pivot table for heatmap
    heatmap_data = filtered_data.groupby(['category', 'region'])['revenue'].mean().unstack()
    
    fig_heatmap = px.imshow(
        heatmap_data,
        title='Average Revenue by Category and Region',
        labels=dict(x="Region", y="Category", color="Revenue"),
        aspect='auto'
    )
    st.plotly_chart(fig_heatmap, use_container_width=True)

def display_settings_dashboard():
    """Display dashboard settings"""
    
    st.subheader("⚙️ Dashboard Settings")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Display Options**")
        
        auto_refresh = st.checkbox("Auto Refresh", value=False)
        if auto_refresh:
            refresh_interval = st.slider("Refresh Interval (seconds)", 5, 60, 30)
        
        show_grid = st.checkbox("Show Grid Lines", value=True)
        dark_theme = st.checkbox("Dark Theme", value=False)
        
        st.write("**Data Options**")
        
        if st.button("Refresh Data"):
            st.session_state['dashboard_data'] = generate_dashboard_data()
            st.success("Data refreshed!")
        
        if st.button("Export Data"):
            csv = st.session_state['dashboard_data'].to_csv(index=False)
            st.download_button(
                label="Download CSV",
                data=csv,
                file_name="dashboard_data.csv",
                mime="text/csv"
            )
    
    with col2:
        st.write("**Performance Metrics**")
        
        data = st.session_state['dashboard_data']
        
        st.metric("Data Points", len(data))
        st.metric("Date Range", f"{{(data['date'].max() - data['date'].min()).days}} days")
        st.metric("Categories", data['category'].nunique())
        st.metric("Regions", data['region'].nunique())
        
        st.write("**About This Dashboard**")
        st.info("""
        This interactive dashboard demonstrates:
        
        - **Real-time Analytics**: Live data visualization
        - **Interactive Filtering**: Dynamic data exploration
        - **Multiple Chart Types**: Various visualization options
        - **Export Capabilities**: Data download functionality
        - **Responsive Design**: Mobile-friendly interface
        
        Navigate back to the portfolio to explore more projects!
        """)

if __name__ == "__main__":
    main()
'''

def main():
    """Main function to run the app generator"""
    
    parser = argparse.ArgumentParser(description="Generate Streamlit apps with portfolio integration")
    parser.add_argument("project_path", help="Path to create the project")
    parser.add_argument("--type", choices=['basic', 'ml', 'cv', 'nlp', 'dashboard'], 
                       default='basic', help="Type of app to create")
    parser.add_argument("--name", help="Project name", required=True)
    
    args = parser.parse_args()
    
    generator = StreamlitAppGenerator()
    generator.create_app(args.project_path, args.type, args.name)

if __name__ == "__main__":
    main()