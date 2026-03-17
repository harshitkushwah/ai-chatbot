# NOVA — Flask AI Chatbot

A sleek AI-powered chatbot web app built with Python + Flask + Claude API.

## Project Structure

```
chatbot/
├── app.py               # Flask backend
├── requirements.txt     # Dependencies
├── README.md
└── templates/
    └── index.html       # Frontend UI
```

## Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set your Anthropic API key
```bash
# macOS / Linux
export ANTHROPIC_API_KEY="your-api-key-here"

# Windows (cmd)
set ANTHROPIC_API_KEY=your-api-key-here

# Windows (PowerShell)
$env:ANTHROPIC_API_KEY="your-api-key-here"
```

Get your API key at: https://console.anthropic.com

### 3. Run the app
```bash
python app.py
```

### 4. Open in browser
```
http://localhost:5000
```

## Features
- 💬 Real-time chat with Claude AI
- 🧠 Conversation memory (multi-turn context)
- 🎨 Sleek dark terminal UI
- 📋 Markdown + code block rendering
- 🗑️ Clear chat history button
- ⌨️ Enter to send, Shift+Enter for newline

## API Endpoints
| Method | Endpoint | Description              |
|--------|----------|--------------------------|
| GET    | `/`      | Serve the chat UI        |
| POST   | `/chat`  | Send a message, get reply|
| POST   | `/clear` | Clear conversation history|
