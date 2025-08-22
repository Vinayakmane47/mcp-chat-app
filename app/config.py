"""
Configuration management for the Streamlit chatbot.
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Configuration class for the chatbot application."""
    
    # OpenAI Configuration
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
    
    # Chat Configuration
    MAX_TOKENS = 1000
    TEMPERATURE = 0.7
    
    # Streamlit Configuration
    PAGE_TITLE = "AI Chatbot"
    PAGE_ICON = "robot"
    LAYOUT = "wide"
    
    # Session State Keys
    CHAT_HISTORY_KEY = "chat_history"
    USER_INPUT_KEY = "user_input"
    STREAMING_ENABLED_KEY = "streaming_enabled"
    
    @classmethod
    def validate_config(cls):
        """Validate that required configuration is present."""
        if not cls.OPENAI_API_KEY:
            raise ValueError(
                "OPENAI_API_KEY not found in environment variables. "
                "Please set it in your .env file."
            )
