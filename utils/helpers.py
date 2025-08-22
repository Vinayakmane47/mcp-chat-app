"""
Helper utility functions for the chatbot application.
"""
import re
from typing import List, Dict, Any

def sanitize_input(text: str) -> str:
    """
    Sanitize user input to prevent injection attacks.
    
    Args:
        text: Input text to sanitize
        
    Returns:
        str: Sanitized text
    """
    if not text:
        return ""
    
    # Remove potentially dangerous characters
    text = re.sub(r'[<>"\']', '', text)
    
    # Trim whitespace
    text = text.strip()
    
    return text

def format_message_for_display(message: Dict[str, str]) -> str:
    """
    Format a message for display in the UI.
    
    Args:
        message: Message dictionary with 'role' and 'content'
        
    Returns:
        str: Formatted message text
    """
    content = message.get('content', '')
    
    # Basic formatting for code blocks
    content = re.sub(r'```(\w+)?\n(.*?)\n```', r'<pre><code>\2</code></pre>', content, flags=re.DOTALL)
    
    # Format inline code
    content = re.sub(r'`([^`]+)`', r'<code>\1</code>', content)
    
    return content

def validate_api_key(api_key: str) -> bool:
    """
    Validate OpenAI API key format.
    
    Args:
        api_key: API key to validate
        
    Returns:
        bool: True if valid format, False otherwise
    """
    if not api_key:
        return False
    
    # OpenAI API keys typically start with 'sk-' and are 51 characters long
    pattern = r'^sk-[A-Za-z0-9]{48}$'
    return bool(re.match(pattern, api_key))

def truncate_text(text: str, max_length: int = 100) -> str:
    """
    Truncate text to a maximum length.
    
    Args:
        text: Text to truncate
        max_length: Maximum length allowed
        
    Returns:
        str: Truncated text
    """
    if len(text) <= max_length:
        return text
    
    return text[:max_length-3] + "..."

def count_tokens_estimate(text: str) -> int:
    """
    Rough estimate of token count for text.
    This is a simple approximation - OpenAI's actual tokenizer is more complex.
    
    Args:
        text: Text to estimate tokens for
        
    Returns:
        int: Estimated token count
    """
    # Rough approximation: 1 token = 4 characters for English text
    return len(text) // 4
