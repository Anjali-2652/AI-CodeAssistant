# 💻 Ollama Code Assistant

A multi-language code assistance application powered by Streamlit, LangChain, and Ollama's CodeLlama model. Get AI-powered help with coding in any programming language through an interactive chat interface.

## Features

- **Multi-Language Support**: Ask about any programming language
- **Interactive Chat**: Clean, user-friendly Streamlit interface
- **Local AI Processing**: Uses Ollama's CodeLlama model for code assistance
- **Multiple Chat Sessions**: Create and switch between different chat conversations
- **Chat History**: View recent messages from your current conversation
- **Session Management**: Clear chats and manage conversation history

## Requirements

- Python 3.8+
- Ollama with CodeLlama model installed
- Dependencies listed in `requirements.txt`

## Installation

1. **Clone or download the project**
   ```bash
   cd ollama-CodeAssistant
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install and run Ollama**
   - Download Ollama from [ollama.ai](https://ollama.ai)
   - Install and run the application
   - Pull the CodeLlama model:
     ```bash
     ollama pull codellama:latest
     ```
   - Ensure Ollama is running (default: localhost:11434)

## Usage

Start the Streamlit application:

```bash
streamlit run client.py
```

The application will open in your default web browser at `http://localhost:8501`

### How to Use

1. **Create a Chat**: Enter a title in the sidebar and click "➕ Start New Chat"
2. **Ask Questions**: Type your coding questions in the input box at the bottom
3. **View History**: Expand "📜 Chat History" in the sidebar to see recent messages
4. **Switch Chats**: Use the dropdown menu to switch between different conversations
5. **Clear Chat**: Click "🗑️ Clear Current Chat" to start fresh

## Project Structure

```
ollama-CodeAssistant/
├── client.py           # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Key Technologies

- **Streamlit**: Web framework for building the UI
- **LangChain**: Framework for building with language models
- **Ollama**: Local LLM running CodeLlama model
- **CodeLlama**: Meta's code generation and understanding model

## Configuration

The application is configured with the following settings:
- **Model**: `codellama:latest`
- **Temperature**: 0.3 (more deterministic responses)
- **Max Tokens**: 512

You can modify these settings in the `client.py` file if needed.

## Troubleshooting

- **Connection Error**: Ensure Ollama is running and accessible at `localhost:11434`
- **Model Not Found**: Run `ollama pull codellama:latest` to download the model
- **Slow Responses**: CodeLlama inference can be slow on CPU; consider using a GPU for better performance

## Future Enhancements

- [ ] Support for multiple LLM models
- [ ] Code syntax highlighting
- [ ] Export chat history
- [ ] Custom system prompts
- [ ] Model parameter customization UI


## Notes

This is a local-first solution - all processing happens on your machine with no external API calls, ensuring privacy and reducing latency.
