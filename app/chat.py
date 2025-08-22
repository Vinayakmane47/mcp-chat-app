"""
Chat functionality for the Streamlit chatbot.
"""
import streamlit as st
from openai import OpenAI
from typing import List, Dict, Any
from config import Config

class ChatBot:
    """ChatBot class to handle conversation with OpenAI API."""
    
    def __init__(self):
        """Initialize the chatbot with OpenAI client."""
        self.client = OpenAI(api_key=Config.OPENAI_API_KEY)
        self.model = Config.OPENAI_MODEL
        self.temperature = Config.TEMPERATURE
        self.max_tokens = Config.MAX_TOKENS
    
    def get_response(self, messages: List[Dict[str, str]]) -> str:
        """
        Get response from OpenAI API.
        
        Args:
            messages: List of message dictionaries with 'role' and 'content'
            
        Returns:
            str: AI response text
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=self.temperature,
                max_tokens=self.max_tokens
            )
            return response.choices[0].message.content
        except Exception as e:
            st.error(f"Error getting response from OpenAI: {str(e)}")
            return "I'm sorry, I encountered an error. Please try again."
    
    def get_streaming_response(self, messages: List[Dict[str, str]], placeholder):
        """
        Get streaming response from OpenAI API.
        
        Args:
            messages: List of message dictionaries with 'role' and 'content'
            placeholder: Streamlit placeholder for streaming text
            
        Returns:
            str: Complete AI response text
        """
        try:
            full_response = ""
            stream = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=self.temperature,
                max_tokens=self.max_tokens,
                stream=True
            )
            
            for chunk in stream:
                if chunk.choices[0].delta.content is not None:
                    full_response += chunk.choices[0].delta.content
                    # Update the placeholder with the current response
                    placeholder.markdown(full_response + "|")
            
            # Final update without the cursor
            placeholder.markdown(full_response)
            return full_response
            
        except Exception as e:
            st.error(f"Error getting streaming response from OpenAI: {str(e)}")
            return "I'm sorry, I encountered an error. Please try again."
    
    def format_messages(self, chat_history: List[Dict[str, str]]) -> List[Dict[str, str]]:
        """
        Format chat history for OpenAI API.
        
        Args:
            chat_history: List of message dictionaries
            
        Returns:
            List[Dict[str, str]]: Formatted messages for API
        """
        messages = []
        
        # Add system message
        messages.append({
            "role": "system",
            "content": "You are a helpful AI assistant. Provide clear, concise, and accurate responses."
        })
        
        # Add conversation history
        for message in chat_history:
            messages.append({
                "role": message["role"],
                "content": message["content"]
            })
        
        return messages
    
    def add_message(self, chat_history: List[Dict[str, str]], role: str, content: str) -> List[Dict[str, str]]:
        """
        Add a new message to chat history.
        
        Args:
            chat_history: Current chat history
            role: Message role ('user' or 'assistant')
            content: Message content
            
        Returns:
            List[Dict[str, str]]: Updated chat history
        """
        chat_history.append({
            "role": role,
            "content": content
        })
        return chat_history
    
    def clear_history(self) -> List[Dict[str, str]]:
        """
        Clear chat history.
        
        Returns:
            List[Dict[str, str]]: Empty chat history
        """
        return []
