# Day 02 – Interactive AI Chatbot

## Objective
Build an interactive command-line chatbot using Python and the Google Gemini API that maintains conversation context across multiple turns.

## Features
- Continuous conversation using a `while` loop.
- Custom system instructions to guide chatbot behavior.
- Conversation history maintained within the same chat session.
- Configurable thinking level using Gemini's thinking configuration.
- Clean exit using `exit` or `quit`.

## Technologies Used
- Python
- Google Gemini API (`gemini-3.5-flash-lite`)
- Google GenAI SDK (`google-genai`)
- `python-dotenv`
- VS Code

## Setup and Execution

From the repository root, activate your existing virtual environment in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install google-genai python-dotenv
```

Create a `.env` file in the repository root and add your Gemini API key:

```env
GOOGLE_API_KEY=your_api_key_here
```

Keep `.env` and `.venv/` excluded from Git using `.gitignore`.

Run the chatbot:

```powershell
cd day-02
python main.py
```

## How It Works
1. `load_dotenv()` loads the API key from the environment file.
2. `genai.Client()` initializes the Gemini API client.
3. `GenerateContentConfig` configures system instructions and thinking level.
4. `client.chats.create()` creates a chat session.
5. `input()` accepts user messages inside a continuous loop.
6. `chat.send_message()` sends each message while preserving conversation history.
7. `response.text` displays the AI response.
8. Typing `exit` or `quit` terminates the program.

## Sample Conversation

Illustrative example based on the conversation-memory test:

```text
You: My name is Kirthana.
AI: Hello, Kirthana!
You: What is my name?
AI: Your name is Kirthana.
You: I am learning Python.
AI: That's interesting!
You: What am I learning?
AI: You are learning Python.
You: exit
```

## Key Learning Outcomes
- Integrating the Gemini API with Python.
- Creating multi-turn chat sessions.
- Using system instructions to control chatbot behavior.
- Understanding temperature and thinking-level configuration. Custom temperature settings are not effective for the selected model if ignored by the API.
- Managing user input and securely storing API credentials.

## Result
The chatbot demonstrated multi-turn conversation context by recalling the user's name and learning topic within the same session. Conversation history is not permanently stored across program restarts.
