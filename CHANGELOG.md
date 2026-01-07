# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [3.0.0] - 2026-01-07

### 🔥 CRITICAL FIX - PyTorch 2.6+ Compatibility

#### Fixed
- **MAJOR**: Resolved "Weights only load failed" error with PyTorch 2.6+
  - sklearn.preprocessing._label.LabelEncoder pickle loading issue
  - Implemented safe_torch_load() function with fallback mechanisms
  - Added weights_only=False for trusted model checkpoints
  - Backward compatible with PyTorch 2.x versions
  
- **Model Loading**: Enhanced model loading with comprehensive error handling
  - Added try-catch blocks for all file operations
  - Implemented safe_pickle_load() for pickle files
  - Better error messages with actionable solutions
  
- **Stability**: Improved overall application stability
  - Added model file validation before loading
  - Implemented graceful error recovery
  - Enhanced exception handling throughout codebase

#### Added
- **Error Handling**:
  - Comprehensive error messages with troubleshooting steps
  - Model file existence validation
  - System status indicators in sidebar
  - Detailed error expansion panels
  
- **User Experience**:
  - Better loading indicators and progress messages
  - Model status badges (Loaded/Not Loaded)
  - Model metadata viewer
  - Reload model functionality
  
- **Documentation**:
  - Expanded troubleshooting guide
  - Step-by-step setup instructions
  - API reference documentation
  - Common issues and solutions

#### Changed
- **model_loader.py**: Complete rewrite with security focus
  - safe_torch_load() with multiple fallback strategies
  - safe_pickle_load() with error handling
  - Enhanced get_career_recommendations() with better scoring
  - Added check_model_files() validation function
  - Improved code documentation and type hints
  
- **app.py**: Enhanced main application
  - Better error messages and user feedback
  - Model status monitoring
  - Improved tab organization
  - Enhanced UI components
  
- **requirements.txt**: Updated dependencies
  - Compatible with PyTorch 2.6+
  - Updated transformers to 4.38.0
  - Updated sentence-transformers to 2.5.1

#### Security
- Implemented secure model loading practices
- Added validation for trusted model sources
- Enhanced error handling to prevent crashes
- Added file integrity checks

### Performance
- Reduced model loading time with optimized checks
- Better memory management
- Faster inference with pre-computed embeddings
- Optimized hybrid recommendation scoring

### Developer Experience
- Cleaner code structure
- Better code documentation
- Comprehensive type hints
- Modular utility functions

---

## [2.5.0] - 2024-12-15

### Added
- Google Drive integration for dataset management
- Mixed precision training (FP16) for 2x speedup
- Auto-checkpointing with resume capability
- Memory optimization for 10x larger datasets
- Enhanced data pipeline with chunked processing
- Real-time training progress monitoring
- Automatic model backup to Drive

### Changed
- Training workflow now uses Google Drive directly
- Improved data loading performance
- Better GPU memory utilization

### Fixed
- Google Colab upload timeout issues
- Memory errors with large datasets
- Training interruption handling

---

## [2.0.0] - 2024-11-01

### Added
- Multi-source training support:
  - Career Q&A dataset
  - Skills mapping
  - Job descriptions
  - Books recommendations
- OpenRouter AI agent integration
- Access to 300+ AI models
- roadmap.sh integration for career roadmaps
- Interactive AI Career Coach
- Books recommendation system
- Interview preparation module
- Salary insights

### Changed
- Complete UI overhaul with modern design
- Enhanced recommendation algorithm
- Improved model architecture
- Better resource organization

---

## [1.0.0] - 2024-08-15

### Added
- Initial release
- Basic career recommendation model
- sentence-transformers based architecture
- Learning resources finder
- Interview Q&A database
- Simple Streamlit interface
- Basic model training script

### Features
- Career matching based on skills and interests
- Top-5 career recommendations
- Confidence scores
- Learning resource suggestions

---

## Types of Changes

- `Added` for new features
- `Changed` for changes in existing functionality
- `Deprecated` for soon-to-be removed features
- `Removed` for now removed features
- `Fixed` for any bug fixes
- `Security` in case of vulnerabilities
