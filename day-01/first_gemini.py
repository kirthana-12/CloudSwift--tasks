
from dotenv import load_dotenv
from google import genai
from pathlib import Path

# Load .env from the main project folder
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

# Create Gemini client
client = genai.Client()

prompt = """
What is LangChain?

Please provide a detailed explanation of its features,
use cases, and benefits in the context of natural language
processing and machine learning.

Additionally, include examples of how LangChain can be
implemented in real-world applications.
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
)

print(response.text)
