# Models Directory

This directory should contain the trained model files.

## Required Files

After training your model or extracting `trained_models.zip`, this directory should contain:

```
models/
├── career_model_cpu.pth        # PyTorch model checkpoint (~80MB)
├── label_encoder.pkl           # Sklearn label encoder (~10KB)
├── career_embeddings.npy       # Pre-computed embeddings (~5MB)
└── model_metadata.json         # Model configuration (~1KB)
```

## How to Get Models

### Option 1: Use Pre-trained Models

If you have `trained_models.zip`:

```bash
# From streamlit_app directory
unzip trained_models.zip -d models/
```

### Option 2: Train Your Own Models

1. Open `colab/Enhanced_Training_Google_Drive.ipynb` in Google Colab
2. Follow the training instructions
3. Download `trained_models.zip`
4. Extract here

## File Descriptions

### career_model_cpu.pth
- PyTorch model checkpoint optimized for CPU inference
- Contains model architecture and trained weights
- Size: ~80MB

### label_encoder.pkl
- Sklearn LabelEncoder for career categories
- Maps career names to numeric labels
- Size: ~10KB

### career_embeddings.npy
- Pre-computed career embeddings for similarity search
- NumPy array format
- Size: ~5MB

### model_metadata.json
- Model configuration and metadata
- Training date, version, number of classes, etc.
- Size: ~1KB

## Troubleshooting

### "Model files not found" Error

**Cause**: Required files are missing from this directory

**Solution**:
1. Check if all 4 files exist
2. If missing, extract trained_models.zip
3. Ensure files are in `streamlit_app/models/` directory

### "Failed to load model checkpoint" Error

**Cause**: Corrupted or incomplete model files

**Solution**:
1. Re-download trained_models.zip
2. Extract again
3. Retrain model if issue persists

### "PyTorch weights_only error"

**Cause**: PyTorch 2.6+ security restrictions

**Solution**: This is FIXED in v3.0! The new code handles this automatically.

## Security Note

These model files should be treated as trusted sources. The application uses `weights_only=False` to load them, which is safe for models you've trained yourself or received from trusted sources.

Never load model files from unknown or untrusted sources.

## Model Versioning

Track your model versions by checking `model_metadata.json`:

```json
{
  "version": "3.0",
  "training_date": "2026-01-07",
  "num_classes": 50,
  "model_config": {
    "base_model": "sentence-transformers/all-MiniLM-L6-v2",
    "hidden_dim": 256,
    "dropout": 0.3
  }
}
```

## Need Help?

- Check the main README.md
- Read INSTALLATION.md in docs/
- Open an issue on GitHub
