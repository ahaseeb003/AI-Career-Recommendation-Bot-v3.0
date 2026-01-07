# Troubleshooting Guide - AI Career Bot v3.0

Comprehensive solutions for common issues and errors.

---

## Table of Contents

1. [Installation Issues](#installation-issues)
2. [Model Loading Errors](#model-loading-errors)
3. [PyTorch Issues](#pytorch-issues)
4. [Application Errors](#application-errors)
5. [Training Issues](#training-issues)
6. [API & Network Issues](#api--network-issues)
7. [Performance Issues](#performance-issues)
8. [Deployment Issues](#deployment-issues)

---

## Installation Issues

### Issue: "pip: command not found"

**Symptoms**: Can't run pip commands

**Solutions**:

**Windows**:
```cmd
python -m pip install --upgrade pip
```

**macOS/Linux**:
```bash
python3 -m pip install --upgrade pip
# Or
sudo apt install python3-pip  # Ubuntu/Debian
brew install python@3.10      # macOS
```

---

### Issue: "Permission denied" during installation

**Symptoms**: Error when installing packages

**Solutions**:

```bash
# Option 1: Use virtual environment (Recommended)
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate      # Windows
pip install -r requirements.txt

# Option 2: Install for user only
pip install --user -r requirements.txt

# Option 3: Use sudo (NOT recommended)
sudo pip install -r requirements.txt  # macOS/Linux only
```

---

### Issue: "Package compatibility conflicts"

**Symptoms**: Conflicting dependency versions

**Solutions**:

```bash
# Clean install in fresh virtual environment
rm -rf venv  # or delete venv folder on Windows
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# If still fails, install packages one by one
pip install streamlit==1.32.0
pip install torch==2.2.0
pip install transformers==4.38.0
# ... etc
```

---

## Model Loading Errors

### Issue: "Model files not found"

**Error Message**:
```
❌ Model files not found: Model checkpoint not found: career_model_cpu.pth
```

**Symptoms**: Application shows error about missing model files

**Solutions**:

1. **Check file location**:
   ```bash
   cd streamlit_app
   ls models/
   ```
   Should show:
   - career_model_cpu.pth
   - label_encoder.pkl
   - career_embeddings.npy
   - model_metadata.json

2. **Extract models if you have ZIP**:
   ```bash
   cd streamlit_app
   unzip trained_models.zip -d models/
   ```

3. **Train models if files missing**:
   - Open `colab/Enhanced_Training_Google_Drive.ipynb`
   - Follow training instructions
   - Download and extract trained_models.zip

---

### Issue: "Weights only load failed" (PyTorch 2.6+)

**Error Message**:
```
Unsupported global: GLOBAL sklearn.preprocessing._label.LabelEncoder was not an allowed global
```

**Symptoms**: This was the MAIN BUG in original version

**Solution**: This is **FIXED in v3.0**! The new code automatically handles this.

If you still see this error:
1. Make sure you're using the latest `model_loader.py` from v3.0
2. Check that you have the fixed code with `safe_torch_load()` function
3. Verify PyTorch version: `python -c "import torch; print(torch.__version__)"`

**Technical Details**:
- PyTorch 2.6 changed `weights_only` default from False to True
- Our fix uses `weights_only=False` for trusted model files
- Safe for models you trained yourself

---

### Issue: "Failed to load pickle file"

**Error Message**:
```
RuntimeError: Failed to load pickle file label_encoder.pkl
```

**Symptoms**: Error when loading label_encoder.pkl

**Solutions**:

1. **Check file corruption**:
   ```bash
   # Check file size (should be ~10KB)
   ls -lh models/label_encoder.pkl
   ```

2. **Re-download or retrain**:
   - File might be corrupted
   - Re-extract from trained_models.zip
   - Or retrain model

3. **Check Python version compatibility**:
   ```bash
   python --version  # Should be 3.8+
   ```

---

## PyTorch Issues

### Issue: "No module named 'torch'"

**Symptoms**: ImportError for torch

**Solutions**:

```bash
# Install PyTorch
pip install torch==2.2.0

# Or with CUDA support (if you have NVIDIA GPU)
pip install torch==2.2.0 torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

---

### Issue: "torch.load() compatibility error"

**Symptoms**: Errors when loading checkpoint

**Solutions**:

1. **Use latest code** (v3.0 has fix)
2. **Check PyTorch version**:
   ```python
   import torch
   print(torch.__version__)  # Should be 2.x
   ```

3. **Manual fix if needed**:
   ```python
   # In model_loader.py, use:
   checkpoint = torch.load(file_path, map_location='cpu', weights_only=False)
   ```

---

## Application Errors

### Issue: "Port 8501 already in use"

**Error Message**:
```
OSError: [Errno 48] Address already in use
```

**Symptoms**: Can't start Streamlit app

**Solutions**:

```bash
# Option 1: Use different port
streamlit run app.py --server.port 8502

# Option 2: Kill existing process
# Find process
lsof -i :8501  # macOS/Linux
netstat -ano | findstr :8501  # Windows

# Kill process
kill -9 <PID>  # macOS/Linux
taskkill /PID <PID> /F  # Windows

# Option 3: Restart system
```

---

### Issue: "Streamlit command not found"

**Symptoms**: Can't run `streamlit` command

**Solutions**:

```bash
# Make sure virtual environment is activated
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate      # Windows

# Install streamlit
pip install streamlit

# Run with python module
python -m streamlit run app.py
```

---

### Issue: "Module not found" errors

**Symptoms**: ImportError for various modules

**Solutions**:

```bash
# Install all requirements
pip install -r requirements.txt

# Or install specific missing module
pip install <module_name>

# Check installed packages
pip list
```

---

## Training Issues

### Issue: "Google Colab GPU timeout"

**Symptoms**: Training stops in middle

**Solutions**:

1. **This is FIXED with Google Drive integration!**
   - V3.0 loads data from Drive (no upload needed)
   - No more timeouts

2. **Use checkpointing**:
   - Training auto-saves every epoch
   - Can resume from checkpoint

3. **Reduce dataset size** for testing:
   - Use smaller sample
   - Increase later

---

### Issue: "Out of memory during training"

**Error Message**:
```
RuntimeError: CUDA out of memory
```

**Symptoms**: Training crashes with OOM

**Solutions**:

```python
# In training config:
CONFIG['batch_size'] = 16  # Reduce from 32
CONFIG['max_length'] = 64  # Reduce from 128

# Use gradient accumulation
CONFIG['gradient_accumulation_steps'] = 2

# Or use CPU
device = 'cpu'
```

---

### Issue: "Dataset format errors"

**Symptoms**: CSV reading errors

**Solutions**:

1. **Check CSV format**:
   ```csv
   role,question,answer
   Data Scientist,"What do they do?","They analyze data..."
   ```

2. **Check encoding**:
   ```python
   # Save with UTF-8
   df.to_csv('career_qa.csv', encoding='utf-8', index=False)
   ```

3. **Check column names** (must match exactly):
   - career_qa.csv: `role`, `question`, `answer`
   - skills_mapping.csv: `role`, `skills`, `description`

---

## API & Network Issues

### Issue: "OpenRouter API errors"

**Error Message**:
```
❌ Error connecting to AI service: 401 Unauthorized
```

**Symptoms**: AI Career Coach doesn't work

**Solutions**:

1. **Check API key**:
   - Verify key is correct
   - Check for extra spaces
   - Get new key from openrouter.ai

2. **Check credits**:
   - OpenRouter requires credits
   - Add credits to account

3. **Try different model**:
   ```python
   # Instead of default, try:
   model = "anthropic/claude-3.5-sonnet"
   # or
   model = "openai/gpt-3.5-turbo"
   ```

---

### Issue: "Connection timeout"

**Symptoms**: Slow or failing API calls

**Solutions**:

1. **Check internet connection**
2. **Increase timeout**:
   ```python
   response = requests.post(url, timeout=60)  # 60 seconds
   ```
3. **Use different network**
4. **Check firewall settings**

---

## Performance Issues

### Issue: "Slow model loading"

**Symptoms**: Takes too long to load model

**Solutions**:

1. **Use caching** (already enabled):
   ```python
   @st.cache_resource
   def get_cached_model():
       load_model()
   ```

2. **Use SSD** instead of HDD
3. **Close other applications**
4. **Check antivirus** (might scan files)

---

### Issue: "Slow inference"

**Symptoms**: Recommendations take too long

**Solutions**:

1. **Use CPU-optimized model** (default)
2. **Reduce max_length**:
   ```python
   max_length = 64  # Instead of 128
   ```

3. **Use embeddings-only mode**:
   ```python
   recommendations = get_career_recommendations(
       query, 
       use_hybrid=False  # Faster
   )
   ```

---

### Issue: "High memory usage"

**Symptoms**: Application uses too much RAM

**Solutions**:

1. **Close unnecessary tabs**
2. **Restart application**
3. **Use smaller model** (if available)
4. **Increase system RAM**

---

## Deployment Issues

### Issue: "Streamlit Cloud deployment fails"

**Symptoms**: Deployment error on Streamlit Cloud

**Solutions**:

1. **Check requirements.txt**:
   - All dependencies listed
   - Compatible versions

2. **Check file paths**:
   - Use relative paths
   - Not absolute paths

3. **Add .streamlit/config.toml**:
   ```toml
   [server]
   headless = true
   port = 8501
   enableCORS = false
   ```

---

### Issue: "Docker build fails"

**Symptoms**: Docker image won't build

**Solutions**:

1. **Check Dockerfile**:
   ```dockerfile
   FROM python:3.10-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install --no-cache-dir -r requirements.txt
   COPY . .
   EXPOSE 8501
   CMD ["streamlit", "run", "app.py"]
   ```

2. **Build with verbose**:
   ```bash
   docker build --progress=plain -t ai-career-bot .
   ```

3. **Check .dockerignore**:
   ```
   venv/
   __pycache__/
   *.pyc
   .git/
   ```

---

## Advanced Troubleshooting

### Enable Debug Mode

```python
# In app.py, add:
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Check Streamlit Logs

```bash
# Run with verbose logging
streamlit run app.py --logger.level=debug
```

### Get System Information

```python
import sys
import platform
import torch

print(f"Python: {sys.version}")
print(f"Platform: {platform.platform()}")
print(f"PyTorch: {torch.__version__}")
print(f"CUDA available: {torch.cuda.is_available()}")
```

---

## Still Having Issues?

If none of these solutions work:

1. **Check GitHub Issues**: Search for similar problems
2. **Create New Issue**: Include:
   - Error message (full traceback)
   - Python version
   - OS details
   - Steps to reproduce
3. **Join Community**: Ask in discussions
4. **Contact Support**: Email with details

---

## Prevention Tips

### Best Practices

1. ✅ Always use virtual environment
2. ✅ Keep dependencies up to date
3. ✅ Back up model files
4. ✅ Use version control (Git)
5. ✅ Test changes incrementally
6. ✅ Read error messages carefully
7. ✅ Check documentation first
8. ✅ Keep system updated

### Common Mistakes to Avoid

1. ❌ Running without virtual environment
2. ❌ Using incompatible Python version
3. ❌ Mixing Python 2 and 3
4. ❌ Ignoring version requirements
5. ❌ Using absolute file paths
6. ❌ Not activating virtual environment
7. ❌ Installing packages with sudo
8. ❌ Mixing conda and pip

---

**Most issues have simple solutions!** Check error messages carefully and follow the steps above.

**Still stuck?** Don't hesitate to ask for help! 🤝
