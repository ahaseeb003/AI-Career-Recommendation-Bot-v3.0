# Quick Setup Guide

Get started with AI Career Bot in 5 minutes!

## 📦 What You Need

- Python 3.8+ installed
- Internet connection
- 4GB RAM minimum

## 🚀 5-Minute Setup

### Step 1: Extract Files
```bash
unzip AI_Career_Bot_v3.0_Fixed.zip
cd ai-career-bot-fixed
```

### Step 2: Install Dependencies
```bash
cd streamlit_app
pip install -r requirements.txt
```

### Step 3: Get Model Files

**Option A**: If you have `trained_models.zip`:
```bash
unzip trained_models.zip -d models/
```

**Option B**: Train your own:
- Open `colab/Enhanced_Training_Google_Drive.ipynb` in Google Colab
- Follow instructions
- Download models

### Step 4: Run Application
```bash
streamlit run app.py
```

### Step 5: Open Browser
Go to: http://localhost:8501

## ✅ Verify It Works

1. Check sidebar shows "✅ Model Loaded"
2. Go to Career Matching tab
3. Enter a description
4. Get recommendations!

## 🆘 Having Issues?

- Read `docs/TROUBLESHOOTING.md`
- Check `docs/INSTALLATION.md`
- Open GitHub issue

## 📚 Next Steps

- Read full README.md
- Try AI Career Coach (needs API key)
- Explore career roadmaps
- Train with your own data

## 🔑 Optional: OpenRouter API

For AI Career Coach:
1. Sign up: https://openrouter.ai
2. Get API key
3. Enter in sidebar

## 💡 Quick Tips

- Use Chrome/Firefox for best experience
- Keep terminal open while using
- Press Ctrl+C to stop application
- Check docs/ for detailed guides

## 🎯 What's Fixed in v3.0

- ✅ PyTorch 2.6+ compatibility
- ✅ Better error handling
- ✅ Improved stability
- ✅ Enhanced documentation

**Enjoy discovering your perfect career path!** 🚀
