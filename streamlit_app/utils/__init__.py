"""
AI Career Bot - Utility Modules
"""

__version__ = "3.0.0"
__author__ = "AI Career Bot Contributors"
__license__ = "MIT"

from .model_loader import (
    load_model,
    get_career_recommendations,
    get_model_info,
    get_all_careers,
    check_model_files,
    predict_career
)

from .resource_finder import (
    get_learning_resources,
    get_salary_info
)

from .openrouter_agent import OpenRouterAgent

from .roadmap_fetcher import fetch_career_roadmap

from .books_recommender import recommend_books

__all__ = [
    # Model functions
    'load_model',
    'get_career_recommendations',
    'get_model_info',
    'get_all_careers',
    'check_model_files',
    'predict_career',
    
    # Resource functions
    'get_learning_resources',
    'get_salary_info',
    
    # AI Agent
    'OpenRouterAgent',
    
    # Roadmap
    'fetch_career_fetcher',
    
    # Books
    'recommend_books'
]
