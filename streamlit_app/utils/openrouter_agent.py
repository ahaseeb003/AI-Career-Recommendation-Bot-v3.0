"""
OpenRouter AI Agent - Multi-Model AI Career Coach
Supports 300+ AI models through OpenRouter API
"""

import requests
import json

class OpenRouterAgent:
    """AI Agent powered by OpenRouter API"""
    
    def __init__(self, api_key, model="anthropic/claude-3.5-sonnet"):
        """
        Initialize OpenRouter Agent
        
        Args:
            api_key: OpenRouter API key
            model: Model to use (default: Claude 3.5 Sonnet)
        """
        self.api_key = api_key
        self.model = model
        self.base_url = "https://openrouter.ai/api/v1/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/ai-career-bot",
            "X-Title": "AI Career Bot"
        }
        
        # System prompt for career coaching
        self.system_prompt = """You are an expert AI Career Coach with deep knowledge of:
        - Career paths across technology, business, and creative fields
        - Skill development and learning strategies
        - Interview preparation and job search techniques
        - Salary negotiation and career advancement
        - Industry trends and future job market
        
        Provide detailed, actionable advice that is:
        - Practical and specific
        - Encouraging and supportive
        - Based on current industry standards
        - Tailored to the user's situation
        
        Format your responses with clear structure using markdown:
        - Use headers (##) for main sections
        - Use bullet points for lists
        - Use **bold** for emphasis
        - Include specific examples when helpful
        """
    
    def get_career_advice(self, user_query, context=None):
        """
        Get career advice from the AI agent
        
        Args:
            user_query: User's question or topic
            context: Optional context (e.g., previous recommendations)
        
        Returns:
            AI-generated response
        """
        try:
            # Build messages
            messages = [
                {"role": "system", "content": self.system_prompt}
            ]
            
            # Add context if provided
            if context:
                context_str = "User's Career Matches:\n"
                if isinstance(context, list):
                    for rec in context[:3]:  # Top 3 recommendations
                        context_str += f"- {rec['career']} (Confidence: {rec['confidence']:.1f}%)\n"
                messages.append({
                    "role": "system",
                    "content": f"Context from career matching: {context_str}"
                })
            
            # Add user query
            messages.append({"role": "user", "content": user_query})
            
            # Make API request
            payload = {
                "model": self.model,
                "messages": messages,
                "temperature": 0.7,
                "max_tokens": 2000
            }
            
            response = requests.post(
                self.base_url,
                headers=self.headers,
                json=payload,
                timeout=30
            )
            
            response.raise_for_status()
            
            result = response.json()
            
            if 'choices' in result and len(result['choices']) > 0:
                return result['choices'][0]['message']['content']
            else:
                return "I apologize, but I couldn't generate a response. Please try again."
        
        except requests.exceptions.Timeout:
            return "⏰ Request timed out. Please try again."
        
        except requests.exceptions.RequestException as e:
            return f"❌ Error connecting to AI service: {str(e)}\n\nPlease check your API key and internet connection."
        
        except Exception as e:
            return f"❌ Unexpected error: {str(e)}"
    
    def change_model(self, model):
        """Change the AI model being used"""
        self.model = model
    
    def get_available_models(self):
        """Get list of popular available models"""
        return [
            "anthropic/claude-3.5-sonnet",  # Recommended
            "openai/gpt-4-turbo",
            "google/gemini-pro-1.5",
            "meta-llama/llama-3.1-70b-instruct",
            "anthropic/claude-3-opus",
            "openai/gpt-3.5-turbo",
            "mistralai/mistral-large"
        ]
