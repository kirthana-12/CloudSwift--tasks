
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key from .env
load_dotenv()

# Create Gemini client
client = genai.Client()

# Configure chatbot
config = types.GenerateContentConfig(
    system_instruction=(
        "You are a concise and helpful CloudSwift assistant. "
        "Keep answers short, clear, and beginner-friendly."
    ),
    temperature=0.7,
    thinking_config=types.ThinkingConfig(
        thinking_level=types.ThinkingLevel.LOW
    )
)

# Create chat session
chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=config
)

print("\nCloudSwift CLI Chatbot started!")
print("Type 'exit' or 'quit' to stop.\n")

# Interactive conversation loop
while True:
    user_input = input("You: ").strip()

    if user_input.lower() in ("exit", "quit"):
        print("CloudSwift: Goodbye! Have a great day.")
        break

    if not user_input:
        continue

    try:
        response = chat.send_message(user_input)
        print(f"CloudSwift: {response.text}\n")

    except Exception as e:
        print(f"Error: {e}\n")
