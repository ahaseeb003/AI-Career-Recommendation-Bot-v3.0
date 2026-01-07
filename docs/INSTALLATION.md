# Installation Guide - AI Career Bot v3.0

Complete step-by-step installation instructions for all platforms.

---

## Table of Contents

1. [System Requirements](#system-requirements)
2. [Python Installation](#python-installation)
3. [Project Setup](#project-setup)
4. [Dependency Installation](#dependency-installation)
5. [Model Setup](#model-setup)
6. [Running the Application](#running-the-application)
7. [Troubleshooting](#troubleshooting)

---

## System Requirements

### Minimum Requirements

| Component | Requirement |
|-----------|------------|
| OS | Windows 10/11, macOS 10.15+, Linux (Ubuntu 20.04+) |
| Python | 3.8 or higher |
| RAM | 4GB |
| Storage | 2GB free space |
| Internet | Required for AI features |

### Recommended Requirements

| Component | Requirement |
|-----------|------------|
| OS | Windows 11, macOS 12+, Linux (Ubuntu 22.04+) |
| Python | 3.10 or higher |
| RAM | 8GB or more |
| Storage | 5GB free space |
| GPU | Not required (CPU works fine) |

---

## Python Installation

### Windows

1. **Download Python**:
   - Visit [python.org/downloads](https://www.python.org/downloads/)
   - Download Python 3.10+ installer

2. **Install Python**:
   - Run the installer
   - ✅ **CHECK** "Add Python to PATH"
   - Click "Install Now"

3. **Verify Installation**:
   ```cmd
   python --version
   pip --version
   ```

### macOS

1. **Using Homebrew** (Recommended):
   ```bash
   # Install Homebrew if not installed
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   
   # Install Python
   brew install python@3.10
   ```

2. **Verify Installation**:
   ```bash
   python3 --version
   pip3 --version
   ```

### Linux (Ubuntu/Debian)

```bash
# Update package list
sudo apt update

# Install Python and pip
sudo apt install python3.10 python3-pip python3-venv

# Verify installation
python3 --version
pip3 --version
```

---

## Project Setup

### Method 1: Download ZIP (Easiest)

1. **Download** the project ZIP file
2. **Extract** to a folder: `ai-career-bot-fixed/`
3. **Open Terminal/Command Prompt** in that folder

### Method 2: Git Clone (Recommended for Developers)

```bash
# Clone the repository
git clone https://github.com/your-repo/ai-career-bot-fixed.git

# Navigate to project folder
cd ai-career-bot-fixed
```

---

## Dependency Installation

### Step 1: Create Virtual Environment (Recommended)

**Why?** Keeps project dependencies isolated from system Python.

**Windows:**
```cmd
cd ai-career-bot-fixed\streamlit_app
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
cd ai-career-bot-fixed/streamlit_app
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### Step 2: Install Required Packages

```bash
pip install -r requirements.txt
```

This will install:
- streamlit
- torch
- transformers
- sentence-transformers
- scikit-learn
- numpy
- pandas
- requests

**Installation time**: 5-10 minutes (depends on internet speed)

### Step 3: Verify Installation

```bash
python -c "import streamlit; print('Streamlit:', streamlit.__version__)"
python -c "import torch; print('PyTorch:', torch.__version__)"
python -c "import transformers; print('Transformers:', transformers.__version__)"
```

Expected output:
```
Streamlit: 1.32.0
PyTorch: 2.2.0
Transformers: 4.38.0
```

---

## Model Setup

You have two options:

### Option A: Use Pre-trained Models (Quick Start)

If you have `trained_models.zip`:

```bash
# Navigate to streamlit_app folder
cd streamlit_app

# Extract models
unzip trained_models.zip -d models/

# Verify files exist
ls models/
```

You should see:
- `career_model_cpu.pth`
- `label_encoder.pkl`
- `career_embeddings.npy`
- `model_metadata.json`

### Option B: Train Your Own Models

1. **Open Google Colab**: [colab.research.google.com](https://colab.research.google.com/)

2. **Upload Notebook**:
   - Upload `colab/Enhanced_Training_Google_Drive.ipynb`

3. **Set Runtime**:
   - Runtime → Change runtime type → GPU (T4)

4. **Prepare Dataset**:
   - Create folder in Google Drive: `/My Drive/dataset/`
   - Upload your `career_qa.csv`

5. **Run Training**:
   - Runtime → Run all
   - Wait 10-20 minutes

6. **Download Models**:
   - `trained_models.zip` will download automatically
   - Extract to `streamlit_app/models/`

---

## Running the Application

### Step 1: Start the Application

**Make sure you're in the `streamlit_app` folder:**

```bash
cd streamlit_app
streamlit run app.py
```

### Step 2: Access the Application

The application will automatically open in your browser at:
```
http://localhost:8501
```

If it doesn't open automatically, open this URL manually in your browser.

### Step 3: Verify Everything Works

1. Check **System Status** in sidebar shows "✅ Model Loaded"
2. Go to **Career Matching** tab
3. Enter a test description
4. Click "Get Career Recommendations"
5. Should see career recommendations!

---

## Troubleshooting

### Issue: "command not found: python"

**Windows**: Use `python` command
**macOS/Linux**: Use `python3` command

### Issue: "command not found: pip"

**Windows**: Use `pip` command
**macOS/Linux**: Use `pip3` command

### Issue: "No module named 'streamlit'"

**Solution**: Make sure virtual environment is activated
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

# Then install again
pip install -r requirements.txt
```

### Issue: "Port 8501 is already in use"

**Solution**: Use a different port
```bash
streamlit run app.py --server.port 8502
```

### Issue: "Model files not found"

**Solution**: Check file structure
```bash
cd streamlit_app
ls models/  # Should list 4 files

# If files are missing, extract trained_models.zip
unzip trained_models.zip -d models/
```

### Issue: "torch.load() error"

**Solution**: This is FIXED in v3.0! Make sure you're using the latest code.

If you still see errors, check:
1. Are you using the new `model_loader.py`?
2. Are model files complete (not corrupted)?
3. Try retraining the model

### Issue: "Out of memory"

**Solution**: Close other applications, or use a machine with more RAM.

The application needs:
- Minimum: 4GB RAM
- Recommended: 8GB RAM

---

## Additional Configuration

### OpenRouter API Key (Optional)

For AI Career Coach feature:

1. Sign up at [openrouter.ai](https://openrouter.ai/)
2. Get your API key from dashboard
3. Enter in application sidebar

### Environment Variables (Optional)

Create `.env` file in `streamlit_app` folder:

```env
OPENROUTER_API_KEY=your_api_key_here
DEFAULT_MODEL=anthropic/claude-3.5-sonnet
```

---

## Next Steps

After successful installation:

1. **Try the demo**: Test career recommendations
2. **Read documentation**: Check `docs/` folder
3. **Train your model**: Use your own data
4. **Deploy**: Follow deployment guide
5. **Contribute**: Fork and improve!

---

## Getting Help

- 📚 **Documentation**: Check `docs/` folder
- 🐛 **Issues**: Report on GitHub
- 💬 **Discussions**: Join community chat
- 📧 **Email**: Contact support

---

**Installation Complete!** 🎉

You're ready to use the AI Career Bot. Enjoy discovering career paths!
