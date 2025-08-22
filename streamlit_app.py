"""
Standalone Streamlit application for the AI chatbot with streaming support.
"""
import streamlit as st
import os
from dotenv import load_dotenv
from openai import OpenAI
from typing import List, Dict, Any

# Load environment variables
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

class ChatBot:
    """ChatBot class to handle conversation with OpenAI API."""
    
    def __init__(self):
        """Initialize the chatbot with OpenAI client."""
        self.client = OpenAI(api_key=Config.OPENAI_API_KEY)
        self.model = Config.OPENAI_MODEL
        self.temperature = Config.TEMPERATURE
        self.max_tokens = Config.MAX_TOKENS
    
    def get_response(self, messages: List[Dict[str, str]]) -> str:
        """Get response from OpenAI API."""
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
    
    def get_streaming_response(self, messages: List[Dict[str, str]]):
        """Get streaming response from OpenAI API."""
        try:
            full_response = ""
            
            # Create a placeholder for streaming display
            placeholder = st.empty()
            
            stream = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=self.temperature,
                max_tokens=self.max_tokens,
                stream=True
            )
            
            # Display the streaming response in a chat message
            with st.chat_message("assistant"):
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
        """Format chat history for OpenAI API."""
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
        """Add a new message to chat history."""
        chat_history.append({
            "role": role,
            "content": content
        })
        return chat_history

def initialize_session_state():
    """Initialize session state variables."""
    if Config.CHAT_HISTORY_KEY not in st.session_state:
        st.session_state[Config.CHAT_HISTORY_KEY] = []
    
    if Config.USER_INPUT_KEY not in st.session_state:
        st.session_state[Config.USER_INPUT_KEY] = ""
    
    if Config.STREAMING_ENABLED_KEY not in st.session_state:
        st.session_state[Config.STREAMING_ENABLED_KEY] = True

def setup_page():
    """Configure Streamlit page settings."""
    st.set_page_config(
        page_title=Config.PAGE_TITLE,
        page_icon=Config.PAGE_ICON,
        layout=Config.LAYOUT,
        initial_sidebar_state="expanded"
    )
    
    # Add custom CSS for better chat layout
    st.markdown("""
    <style>
    /* Remove fixed positioning and use normal flow */
    .main .block-container {
        padding-bottom: 20px !important;
        padding-top: 20px !important;
    }
    
    /* Input container styling */
    .stChatInput {
        background-color: #0E1117 !important;
        border: 1px solid #262730 !important;
        border-radius: 10px !important;
        margin-top: 20px !important;
        padding: 10px !important;
    }
    
    /* Input field styling */
    .stChatInput input {
        background-color: #262730 !important;
        border: none !important;
        color: #FAFAFA !important;
        border-radius: 8px !important;
        padding: 12px 16px !important;
    }
    
    /* Input field focus */
    .stChatInput input:focus {
        outline: none !important;
        border: 1px solid #FF4B4B !important;
        box-shadow: 0 0 0 1px #FF4B4B !important;
    }
    
    /* Chat message styling */
    .stChatMessage {
        margin-bottom: 15px !important;
        border-radius: 10px !important;
    }
    
    /* User message styling */
    .stChatMessage[data-testid="user"] {
        background-color: transparent !important;
    }
    
    /* Assistant message styling */
    .stChatMessage[data-testid="assistant"] {
        background-color: #1E1E1E !important;
        padding: 10px !important;
        border-radius: 10px !important;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background-color: #0E1117 !important;
        border-right: 1px solid #262730 !important;
    }
    
    /* Main content area */
    .css-12oz5g7 {
        padding: 20px !important;
    }
    </style>
    """, unsafe_allow_html=True)

def render_header():
    """Render the application header."""
    st.title("AI Chatbot")
    st.markdown("---")
    st.markdown("Chat with an AI assistant powered by OpenAI!")

def render_sidebar():
    """Render the sidebar with controls."""
    with st.sidebar:
        st.header("Settings")
        
        # Model selection
        model_options = ["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo-preview"]
        selected_model = st.selectbox(
            "Choose Model:",
            model_options,
            index=model_options.index(Config.OPENAI_MODEL)
        )
        
        # Temperature slider
        temperature = st.slider(
            "Temperature:",
            min_value=0.0,
            max_value=2.0,
            value=Config.TEMPERATURE,
            step=0.1,
            help="Higher values make output more creative, lower values make it more focused."
        )
        
        # Streaming toggle
        streaming_enabled = st.checkbox(
            "Enable Streaming",
            value=st.session_state.get(Config.STREAMING_ENABLED_KEY, True),
            help="Stream responses in real-time for better user experience"
        )
        st.session_state[Config.STREAMING_ENABLED_KEY] = streaming_enabled
        
        # Clear chat button
        if st.button("Clear Chat History"):
            st.session_state[Config.CHAT_HISTORY_KEY] = []
            st.rerun()
        
        return selected_model, temperature, streaming_enabled

def render_chat_interface(chatbot, model, temperature, streaming_enabled=True):
    """Render the main chat interface."""
    # Update chatbot settings
    chatbot.model = model
    chatbot.temperature = temperature
    
    # Chat input
    user_input = st.chat_input("Ask me anything...")
    
    if user_input:
        # Add user message to history
        st.session_state[Config.CHAT_HISTORY_KEY] = chatbot.add_message(
            st.session_state[Config.CHAT_HISTORY_KEY],
            "user",
            user_input
        )
        
        # Get AI response
        messages = chatbot.format_messages(st.session_state[Config.CHAT_HISTORY_KEY])
        
        if streaming_enabled:
            # Streaming response
            ai_response = chatbot.get_streaming_response(messages)
        else:
            # Non-streaming response
            with st.spinner("AI is thinking..."):
                ai_response = chatbot.get_response(messages)
            
            # Display the response in a chat message
            with st.chat_message("assistant"):
                st.write(ai_response)
        
        # Add AI response to history
        st.session_state[Config.CHAT_HISTORY_KEY] = chatbot.add_message(
            st.session_state[Config.CHAT_HISTORY_KEY],
            "assistant",
            ai_response
        )
        
        # Rerun to update the display
        st.rerun()

def render_chat_history():
    """Render the chat history."""
    chat_history = st.session_state[Config.CHAT_HISTORY_KEY]
    
    # Create a container for chat messages
    with st.container():
        # Display chat messages using Streamlit's built-in chat
        for i, msg in enumerate(chat_history):
            with st.chat_message(msg["role"]):
                st.write(msg["content"])

def main():
    """Main application function."""
    try:
        # Validate configuration
        Config.validate_config()
        
        # Setup
        setup_page()
        initialize_session_state()
        
        # Render UI
        render_header()
        model, temperature, streaming_enabled = render_sidebar()
        
        # Initialize chatbot
        chatbot = ChatBot()
        
        # Main chat area - full width for better mobile experience
        render_chat_history()
        render_chat_interface(chatbot, model, temperature, streaming_enabled)
    
    except ValueError as e:
        st.error(f"Configuration Error: {str(e)}")
        st.info("Please check your .env file and ensure OPENAI_API_KEY is set correctly.")
    except Exception as e:
        st.error(f"An unexpected error occurred: {str(e)}")

if __name__ == "__main__":
    main()
