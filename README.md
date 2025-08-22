# Streamlit Conversational Chatbot

A modern conversational chatbot built with Streamlit and OpenAI API.

## Features

- 🤖 Interactive chat interface
- 💬 Conversation memory
- 🔧 Configurable OpenAI models
- 🎨 Modern UI with Streamlit
- 📝 Message history display
- ⚡ Real-time streaming responses
- 🎛️ Toggle streaming on/off

## Setup

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd mcp-chat-app
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp env.example .env
   ```
   Then edit `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_actual_api_key_here
   ```

4. **Run the application**
   ```bash
   # Option 1: Using the standalone app (recommended)
   streamlit run streamlit_app.py
   
   # Option 2: Using the launcher script
   python run_app.py
   
   # Option 3: Direct streamlit command (if using package structure)
   streamlit run app/main.py
   ```

## Usage

1. Open your browser and navigate to `http://localhost:8501`
2. Start chatting with the AI assistant
3. Your conversation history will be maintained during the session

## Project Structure

```
mcp-chat-app/
├── streamlit_app.py    # Standalone Streamlit app (recommended)
├── app/                # Main application code (package structure)
│   ├── main.py         # Streamlit app entry point
│   ├── chat.py         # Chat functionality
│   └── config.py       # Configuration management
├── utils/              # Utility functions
│   └── helpers.py      # Helper functions
├── requirements.txt    # Python dependencies
├── env.example         # Environment variables template
└── README.md          # This file
```

## Configuration

You can customize the chatbot by modifying the following:

- **Model**: Change `OPENAI_MODEL` in your `.env` file
- **Temperature**: Adjust in `app/config.py`
- **Max tokens**: Modify in `app/config.py`

## Requirements

- Python 3.8+
- OpenAI API key
- Internet connection

## License

MIT License
