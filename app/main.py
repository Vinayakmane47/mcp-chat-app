"""
Main Streamlit application for the AI chatbot.
"""
import streamlit as st
from config import Config
from chat import ChatBot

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
        layout=Config.LAYOUT
    )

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
        
        st.markdown("---")
        st.markdown("### About")
        st.markdown("This chatbot uses OpenAI's API to provide intelligent responses to your questions.")
        
        return selected_model, temperature, streaming_enabled

def render_chat_interface(chatbot, model, temperature, streaming_enabled=True):
    """Render the main chat interface."""
    # Update chatbot settings
    chatbot.model = model
    chatbot.temperature = temperature
    
    # Chat input
    user_input = st.chat_input("Type your message here...")
    
    if user_input:
        # Add user message to history
        st.session_state[Config.CHAT_HISTORY_KEY] = chatbot.add_message(
            st.session_state[Config.CHAT_HISTORY_KEY],
            "user",
            user_input
        )
        
        # Display user message immediately
        with st.chat_message("user"):
            st.write(user_input)
        
        # Get AI response
        with st.chat_message("assistant"):
            if streaming_enabled:
                # Streaming response
                response_placeholder = st.empty()
                messages = chatbot.format_messages(st.session_state[Config.CHAT_HISTORY_KEY])
                ai_response = chatbot.get_streaming_response(messages, response_placeholder)
            else:
                # Non-streaming response
                with st.spinner("AI is thinking..."):
                    messages = chatbot.format_messages(st.session_state[Config.CHAT_HISTORY_KEY])
                    ai_response = chatbot.get_response(messages)
                st.write(ai_response)
        
        # Add AI response to history
        st.session_state[Config.CHAT_HISTORY_KEY] = chatbot.add_message(
            st.session_state[Config.CHAT_HISTORY_KEY],
            "assistant",
            ai_response
        )

def render_chat_history():
    """Render the chat history."""
    chat_history = st.session_state[Config.CHAT_HISTORY_KEY]
    
    if not chat_history:
        st.info("Start a conversation by typing a message below!")
        return
    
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
        
        # Main chat area
        col1, col2, col3 = st.columns([1, 6, 1])
        
        with col2:
            render_chat_history()
            render_chat_interface(chatbot, model, temperature, streaming_enabled)
    
    except ValueError as e:
        st.error(f"Configuration Error: {str(e)}")
        st.info("Please check your .env file and ensure OPENAI_API_KEY is set correctly.")
    except Exception as e:
        st.error(f"An unexpected error occurred: {str(e)}")

if __name__ == "__main__":
    main()
