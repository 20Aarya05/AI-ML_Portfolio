# 🤖 AI Portfolio - Dynamic Project Showcase

A smart, animated portfolio website that **automatically scans your project directories** and creates a beautiful, responsive showcase of your AI/ML projects.

## ✨ Features

### 🔄 **Dynamic Content Loading**

- Automatically scans your project folders
- Detects project types (Kaggle, Personal, Learning)
- Identifies technologies used in each project
- Updates portfolio in real-time

### 🎨 **Modern Design**

- Sleek dark theme with gradient accents
- Smooth animations and transitions
- Responsive design for all devices
- Interactive hover effects and 3D transforms

### 🚀 **Smart Detection**

- **Project Categories**: Computer Vision, NLP, Deep Learning, etc.
- **Technologies**: TensorFlow, PyTorch, Scikit-learn, OpenCV, etc.
- **File Types**: Python scripts, Jupyter notebooks, documentation
- **Project Metadata**: Last modified dates, file counts, descriptions

### 🎮 **Live Streamlit Demos**

- **Seamless Integration**: Travel between portfolio and interactive demos
- **Return Navigation**: Easy way back to portfolio from demos
- **Auto-Detection**: Automatically detects demo-ready projects
- **Template Generation**: Quick setup for new Streamlit apps
- **Mobile Responsive**: Works perfectly on all devices

### 📊 **Live Statistics**

- Total project count
- Projects by category
- Technology usage analytics
- Real-time updates

## 🛠️ Quick Start

### 1. **Setup Portfolio**

```bash
# Navigate to your project root directory
cd /path/to/your/projects

# Clone or copy the portfolio folder
# Make sure it's in the same directory as your project folders
```

### 2. **Run Scanner (Windows)**

```bash
# Double-click or run in command prompt
run_scanner.bat
```

### 3. **Start Live Server**

```bash
# Run the portfolio server with auto-updates
python serve_portfolio.py
```

### 4. **Manual Scanning**

```bash
# Scan once and generate portfolio data
python portfolio_scanner.py

# Watch for changes and auto-update
python portfolio_scanner.py --watch
```

## 📁 Expected Directory Structure

```
your-projects/
├── portfolio/                 # This portfolio system
│   ├── index.html
│   ├── styles.css
│   ├── script.js
│   ├── portfolio_scanner.py
│   └── serve_portfolio.py
├── Kaggle_Competitions/       # Auto-detected as "kaggle" type
│   ├── Kaggle1_SpaceshipTitanic/
│   ├── Kaggle2_Titanic/
│   └── Kaggle3_HousePricePrediction/
├── Personal_Projects/         # Auto-detected as "personal" type
│   ├── Face_Recognition/
│   └── Character_Recognition/
├── SheriyansAI/              # Auto-detected as "learning" type
│   ├── ML/
│   └── DL/
└── Any_Other_Folder/         # Auto-detected as "other" type
```

## 🎮 Streamlit Demo Integration

### **Create Interactive Demos**

Transform your projects into live, interactive demonstrations:

```bash
# Quick setup for existing project
python setup_streamlit_demo.py ../your-project --create-sample

# Generate new demo from template
python create_streamlit_app.py ../new-demo --type ml --name "My ML Demo"
```

### **Supported Demo Types**

- **Basic Apps**: Simple interactive interfaces
- **ML Models**: Model training and prediction demos
- **Computer Vision**: Image processing applications
- **NLP**: Text analysis and processing
- **Dashboards**: Data visualization and analytics

### **Seamless Navigation**

- Users click "Demo" button in portfolio
- Smooth transition animation to Streamlit app
- Return navigation button in Streamlit app
- Preserves user context and settings

### **Auto-Detection**

The portfolio automatically detects demo-ready projects by looking for:

- `app.py` or `streamlit_app.py` files
- `requirements.txt` with Streamlit dependencies
- Files containing 'demo', 'app', or 'streamlit' in the name

## 🔧 Customization

### **Project Type Mapping**

Edit `portfolio_scanner.py` to customize project type detection:

```python
self.project_types = {
    "Kaggle_Competitions": "kaggle",
    "Personal_Projects": "personal",
    "SheriyansAI": "learning",
    "Your_Custom_Folder": "custom_type"
}
```

### **Technology Detection**

Add new technologies to detect:

```python
self.tech_patterns = {
    "Your_Framework": ["pattern1", "pattern2"],
    "Custom_Tool": ["import custom_tool", "custom_tool."]
}
```

### **Styling**

Modify `styles.css` to change:

- Color scheme (CSS variables in `:root`)
- Animations and transitions
- Layout and spacing
- Component styles

## 🎯 How It Works

### 1. **Automatic Scanning**

- Recursively scans project directories
- Reads file contents to detect technologies
- Analyzes project structure and metadata
- Generates project descriptions automatically

### 2. **Smart Classification**

- **Project Types**: Based on folder names and structure
- **Categories**: Analyzed from code content and file types
- **Technologies**: Pattern matching in source code
- **Descriptions**: Generated from README files or inferred from project name

### 3. **Real-time Updates**

- File system monitoring for changes
- Automatic re-scanning when files are modified
- Live portfolio updates without page refresh
- Background processing for smooth UX

## 🌟 Advanced Features

### **Auto-Refresh**

The portfolio automatically refreshes every 5 minutes and when you click the "Refresh Portfolio" button.

### **Filtering**

- Filter by project type (All, Kaggle, Personal, Learning)
- Animated transitions between filter states
- Real-time search capabilities

### **Responsive Design**

- Mobile-first approach
- Touch-friendly interactions
- Optimized for all screen sizes

### **Performance**

- Lazy loading of project data
- Optimized animations with CSS transforms
- Minimal JavaScript footprint

## 🚀 Deployment Options

### **Local Development**

```bash
python serve_portfolio.py
```

### **Static Hosting**

1. Run scanner to generate `portfolio_data.json`
2. Upload all files to any static host (GitHub Pages, Netlify, Vercel)
3. Set up automated scanning with GitHub Actions or similar

### **Dynamic Hosting**

Deploy the Python scanner as a serverless function or API endpoint for real-time updates.

## 🎨 Customization Examples

### **Change Color Scheme**

```css
:root {
  --primary-color: #your-color;
  --secondary-color: #your-secondary;
  --accent-color: #your-accent;
}
```

### **Add New Project Icons**

```javascript
const icon_mappings = {
  your_project_keyword: "fas fa-your-icon",
  // Add more mappings
};
```

### **Custom Descriptions**

```python
descriptions = {
    "your_project": "Your custom description here",
    // Add more custom descriptions
}
```

## 🔍 Troubleshooting

### **No Projects Showing**

- Check if `portfolio_data.json` is generated
- Verify directory structure matches expected format
- Run scanner manually: `python portfolio_scanner.py`

### **Technologies Not Detected**

- Check file extensions are supported (.py, .ipynb)
- Verify technology patterns in `tech_patterns` dictionary
- Files must contain the technology keywords

### **Server Issues**

- Ensure Python 3.7+ is installed
- Check if port 8000 is available
- Try running with different port: modify `PORT` in `serve_portfolio.py`

## 📈 Future Enhancements

- [ ] GitHub integration for automatic README parsing
- [ ] Project performance metrics and analytics
- [ ] Interactive project timeline
- [ ] Code complexity analysis
- [ ] Automated project documentation generation
- [ ] Integration with Kaggle API for competition data
- [ ] Machine learning model performance tracking

## 🤝 Contributing

Feel free to customize and extend this portfolio system! Some ideas:

- Add new project type detectors
- Improve technology recognition
- Create new animation effects
- Add data visualization components

## 📄 License

This portfolio system is open source and free to use for personal and commercial projects.

---

**🎉 Enjoy your dynamic AI portfolio!**

Your projects will now automatically appear in a beautiful, professional showcase that updates itself as you work on new projects.
