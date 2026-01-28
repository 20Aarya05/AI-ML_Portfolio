# 🚀 AI Portfolio Setup Guide

## 🎯 Quick Start (3 Steps)

### 1. **Double-click to start everything:**

```
start_portfolio.bat
```

This will:

- ✅ Scan all your projects automatically
- 🚀 Start the web server
- 🌐 Open your portfolio in the browser
- 🔄 Keep updating automatically

### 2. **Your portfolio is now live at:**

```
http://localhost:8000
```

### 3. **That's it!** 🎉

Your portfolio will automatically:

- Detect new projects when you add them
- Update project information when you modify files
- Refresh the website every 30 seconds

---

## 📁 What Gets Detected

### **Project Types:**

- 🏆 **Kaggle Competitions** (from `Kaggle_Competitions/` folder)
- 💻 **Personal Projects** (from `Personal_Projects/` folder)
- 📚 **Learning Projects** (from `SheriyansAI/` folder)
- 🔧 **Other Projects** (any other folders with code)

### **Technologies Detected:**

- 🐍 Python, Jupyter Notebooks
- 🧠 TensorFlow, PyTorch, Keras
- 📊 Pandas, NumPy, Matplotlib, Seaborn
- 🤖 Scikit-learn, XGBoost
- 👁️ OpenCV, Computer Vision
- 💬 NLP, Text Processing
- 📈 Data Science tools

### **Project Categories:**

- 🖼️ Computer Vision
- 💬 Natural Language Processing (NLP)
- 🧠 Deep Learning
- 🤖 Machine Learning
- 📊 Data Science

---

## 🛠️ Manual Commands

### **Scan Projects Once:**

```bash
python portfolio_scanner.py
```

### **Watch for Changes:**

```bash
python portfolio_scanner.py --watch
```

### **Start Server Only:**

```bash
python serve_portfolio.py
```

---

## 🎨 Customization

### **Edit Colors & Theme:**

Modify `config.json` → `ui_settings` → `theme`

### **Add New Project Types:**

Modify `config.json` → `project_types`

### **Add New Technologies:**

Modify `config.json` → `technology_patterns`

### **Change Auto-Update Interval:**

Modify `config.json` → `scan_settings` → `auto_refresh_interval`

---

## 🔧 Troubleshooting

### **No projects showing?**

- Check if your project folders contain `.py` or `.ipynb` files
- Run `python portfolio_scanner.py` manually to see any errors

### **Server won't start?**

- Make sure Python 3.7+ is installed
- Check if port 8000 is available
- Try running as administrator

### **Technologies not detected?**

- Make sure your code files contain the technology keywords
- Check `config.json` → `technology_patterns` for detection rules

---

## 📱 Features

### **🔄 Auto-Refresh**

- Scans projects every 30 seconds
- Updates portfolio without page reload
- Click "Refresh Portfolio" for manual update

### **🎛️ Filtering**

- Filter by project type (All, Kaggle, Personal, Learning)
- Smooth animations between filters
- Real-time project statistics

### **📱 Responsive Design**

- Works on desktop, tablet, and mobile
- Touch-friendly interactions
- Modern dark theme with animations

### **⚡ Performance**

- Fast project scanning
- Optimized animations
- Minimal resource usage

---

## 🌟 Your Portfolio Features

✅ **Automatically detects all your AI/ML projects**  
✅ **Beautiful animated interface**  
✅ **Real-time updates when you add new projects**  
✅ **Smart technology detection**  
✅ **Project categorization**  
✅ **Responsive design for all devices**  
✅ **Professional showcase ready for sharing**

---

## 🎉 Enjoy Your Dynamic AI Portfolio!

Your projects will now be showcased in a beautiful, professional website that updates itself automatically as you work on new projects.

**Share your portfolio:** Just send the link `http://localhost:8000` while the server is running, or deploy it to any web hosting service!
