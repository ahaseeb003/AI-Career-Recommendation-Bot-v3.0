"""
Model Loader for Career Recommendation System - FIXED VERSION
Handles loading and inference of the trained model with PyTorch 2.6+ compatibility
"""

import torch
import torch.nn as nn
from transformers import AutoTokenizer, AutoModel
from sentence_transformers import SentenceTransformer
import numpy as np
import pickle
import json
from pathlib import Path
import streamlit as st
from sklearn.metrics.pairwise import cosine_similarity
import warnings
warnings.filterwarnings('ignore')

# Model paths
MODEL_DIR = Path(__file__).parent.parent / "models"
MODEL_PATH = MODEL_DIR / "career_model_cpu.pth"
ENCODER_PATH = MODEL_DIR / "label_encoder.pkl"
EMBEDDINGS_PATH = MODEL_DIR / "career_embeddings.npy"
METADATA_PATH = MODEL_DIR / "model_metadata.json"

class CareerClassifier(nn.Module):
    """Career classification model with enhanced architecture"""
    def __init__(self, base_model_name, num_classes, hidden_dim=256, dropout=0.3):
        super(CareerClassifier, self).__init__()
        self.base_model = AutoModel.from_pretrained(base_model_name)
        self.dropout = nn.Dropout(dropout)
        self.classifier = nn.Sequential(
            nn.Linear(self.base_model.config.hidden_size, hidden_dim),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(hidden_dim, hidden_dim // 2),
            nn.ReLU(),
            nn.Dropout(dropout),
            nn.Linear(hidden_dim // 2, num_classes)
        )
    
    def forward(self, input_ids, attention_mask):
        outputs = self.base_model(input_ids=input_ids, attention_mask=attention_mask)
        pooled_output = outputs.last_hidden_state[:, 0, :]
        pooled_output = self.dropout(pooled_output)
        logits = self.classifier(pooled_output)
        return logits

# Global variables for model components
_model = None
_tokenizer = None
_label_encoder = None
_career_embeddings = None
_sentence_model = None
_metadata = None

def safe_torch_load(file_path, map_location='cpu'):
    """
    Safely load PyTorch checkpoint with compatibility for PyTorch 2.6+
    
    Args:
        file_path: Path to the checkpoint file
        map_location: Device to load the model on
    
    Returns:
        Loaded checkpoint dictionary
    """
    try:
        # First try with weights_only=False for backward compatibility
        # This is safe when loading from trusted sources (your own trained models)
        checkpoint = torch.load(file_path, map_location=map_location, weights_only=False)
        return checkpoint
    except Exception as e1:
        print(f"First load attempt failed: {str(e1)}")
        try:
            # Fallback: Try with weights_only=True (more secure but may fail with sklearn objects)
            checkpoint = torch.load(file_path, map_location=map_location, weights_only=True)
            return checkpoint
        except Exception as e2:
            print(f"Second load attempt failed: {str(e2)}")
            raise RuntimeError(f"Failed to load model checkpoint: {str(e2)}")

def safe_pickle_load(file_path):
    """
    Safely load pickle files with error handling
    
    Args:
        file_path: Path to pickle file
    
    Returns:
        Loaded object
    """
    try:
        with open(file_path, 'rb') as f:
            obj = pickle.load(f)
        return obj
    except Exception as e:
        raise RuntimeError(f"Failed to load pickle file {file_path}: {str(e)}")

def load_model():
    """Load all model components with enhanced error handling"""
    global _model, _tokenizer, _label_encoder, _career_embeddings, _sentence_model, _metadata
    
    try:
        # Check if model directory exists
        if not MODEL_DIR.exists():
            raise FileNotFoundError(f"Model directory not found: {MODEL_DIR}")
        
        # Load metadata
        if not METADATA_PATH.exists():
            raise FileNotFoundError(f"Metadata file not found: {METADATA_PATH}")
        
        with open(METADATA_PATH, 'r') as f:
            _metadata = json.load(f)
        
        config = _metadata['model_config']
        print(f"Loading model with config: {config}")
        
        # Load label encoder with safe loading
        if not ENCODER_PATH.exists():
            raise FileNotFoundError(f"Label encoder not found: {ENCODER_PATH}")
        
        _label_encoder = safe_pickle_load(ENCODER_PATH)
        print(f"Loaded label encoder with {len(_label_encoder.classes_)} classes")
        
        # Load embeddings
        if not EMBEDDINGS_PATH.exists():
            raise FileNotFoundError(f"Embeddings file not found: {EMBEDDINGS_PATH}")
        
        _career_embeddings = np.load(EMBEDDINGS_PATH)
        print(f"Loaded embeddings with shape: {_career_embeddings.shape}")
        
        # Initialize tokenizer
        print(f"Loading tokenizer: {config['base_model']}")
        _tokenizer = AutoTokenizer.from_pretrained(config['base_model'])
        
        # Initialize sentence model for similarity search
        print(f"Loading sentence model: {config['base_model']}")
        _sentence_model = SentenceTransformer(config['base_model'])
        
        # Load model checkpoint with safe loading
        if not MODEL_PATH.exists():
            raise FileNotFoundError(f"Model checkpoint not found: {MODEL_PATH}")
        
        print("Loading model checkpoint...")
        checkpoint = safe_torch_load(MODEL_PATH, map_location=torch.device('cpu'))
        
        # Initialize model
        _model = CareerClassifier(
            base_model_name=config['base_model'],
            num_classes=_metadata['num_classes'],
            hidden_dim=config['hidden_dim'],
            dropout=config['dropout']
        )
        
        # Load state dict
        _model.load_state_dict(checkpoint['model_state_dict'])
        _model.eval()
        
        print("Model loaded successfully!")
        return True
    
    except FileNotFoundError as e:
        st.error(f"❌ Model files not found: {str(e)}")
        st.info("""
        **Setup Instructions:**
        1. Download the trained model files (trained_models.zip)
        2. Extract to the 'streamlit_app/models/' directory
        3. Ensure these files exist:
           - career_model_cpu.pth
           - label_encoder.pkl
           - career_embeddings.npy
           - model_metadata.json
        """)
        return False
    
    except Exception as e:
        st.error(f"❌ Error loading model: {str(e)}")
        st.info("💡 Tip: Make sure you're using compatible PyTorch and transformers versions")
        import traceback
        st.code(traceback.format_exc())
        return False

def get_career_recommendations(query, top_k=5, use_hybrid=True):
    """
    Get career recommendations for a given query with enhanced scoring
    
    Args:
        query: User's career description/query
        top_k: Number of recommendations to return
        use_hybrid: Use both model prediction and embedding similarity
    
    Returns:
        List of career recommendations with confidence scores
    """
    global _model, _tokenizer, _label_encoder, _career_embeddings, _sentence_model
    
    if _model is None:
        raise ValueError("Model not loaded. Call load_model() first.")
    
    results = []
    
    try:
        # Method 1: Model-based prediction
        encoding = _tokenizer(
            query,
            add_special_tokens=True,
            max_length=128,
            padding='max_length',
            truncation=True,
            return_tensors='pt'
        )
        
        with torch.no_grad():
            outputs = _model(encoding['input_ids'], encoding['attention_mask'])
            probabilities = torch.nn.functional.softmax(outputs, dim=1)[0]
            
            # Get top predictions
            num_predictions = min(top_k * 2, len(_label_encoder.classes_))
            top_probs, top_indices = torch.topk(probabilities, k=num_predictions)
            
            for prob, idx in zip(top_probs, top_indices):
                career = _label_encoder.inverse_transform([idx.item()])[0]
                results.append({
                    'career': career,
                    'confidence': float(prob.item() * 100),
                    'method': 'model'
                })
        
        # Method 2: Embedding-based similarity (if hybrid mode)
        if use_hybrid and _sentence_model is not None and _career_embeddings is not None:
            query_embedding = _sentence_model.encode([query])[0]
            
            # Calculate similarities
            similarities = cosine_similarity(
                query_embedding.reshape(1, -1),
                _career_embeddings
            )[0]
            
            # Get top similar careers
            num_similar = min(top_k * 2, len(_label_encoder.classes_))
            top_similar_indices = np.argsort(similarities)[-num_similar:][::-1]
            
            for idx in top_similar_indices:
                career = _label_encoder.classes_[idx]
                similarity_score = float(similarities[idx] * 100)
                
                # Check if already in results
                existing = next((r for r in results if r['career'] == career), None)
                if existing:
                    # Combine scores (weighted average: 60% model, 40% similarity)
                    existing['confidence'] = existing['confidence'] * 0.6 + similarity_score * 0.4
                    existing['method'] = 'hybrid'
                else:
                    results.append({
                        'career': career,
                        'confidence': similarity_score,
                        'method': 'similarity'
                    })
        
        # Sort by confidence and return top_k
        results.sort(key=lambda x: x['confidence'], reverse=True)
        return results[:top_k]
    
    except Exception as e:
        st.error(f"Error generating recommendations: {str(e)}")
        return []

def get_model_info():
    """Get model metadata and information"""
    global _metadata
    
    if _metadata is None:
        try:
            with open(METADATA_PATH, 'r') as f:
                _metadata = json.load(f)
        except Exception as e:
            print(f"Error loading metadata: {str(e)}")
            return None
    
    return _metadata

def predict_career(user_input, threshold=0.5):
    """
    Simple prediction function for single career prediction
    
    Args:
        user_input: User's career description
        threshold: Minimum confidence threshold (0.0 to 1.0)
    
    Returns:
        Predicted career and confidence, or None if below threshold
    """
    try:
        recommendations = get_career_recommendations(user_input, top_k=1)
        
        if recommendations and recommendations[0]['confidence'] >= threshold * 100:
            return recommendations[0]
        
        return None
    except Exception as e:
        print(f"Error in prediction: {str(e)}")
        return None

def get_all_careers():
    """Get list of all available careers in the model"""
    global _label_encoder
    
    if _label_encoder is None:
        if not load_model():
            return []
    
    return sorted(_label_encoder.classes_.tolist()) if _label_encoder else []

def check_model_files():
    """Check if all required model files exist"""
    required_files = {
        'Model Checkpoint': MODEL_PATH,
        'Label Encoder': ENCODER_PATH,
        'Embeddings': EMBEDDINGS_PATH,
        'Metadata': METADATA_PATH
    }
    
    missing_files = []
    for name, path in required_files.items():
        if not path.exists():
            missing_files.append(f"{name} ({path.name})")
    
    if missing_files:
        return False, missing_files
    
    return True, []

# Cache the model loading
@st.cache_resource
def get_cached_model():
    """Cache model loading to avoid reloading on every interaction"""
    success = load_model()
    return success

def reset_model():
    """Reset/reload the model (useful for updates)"""
    global _model, _tokenizer, _label_encoder, _career_embeddings, _sentence_model, _metadata
    
    _model = None
    _tokenizer = None
    _label_encoder = None
    _career_embeddings = None
    _sentence_model = None
    _metadata = None
    
    # Clear Streamlit cache
    get_cached_model.clear()
    
    return load_model()
