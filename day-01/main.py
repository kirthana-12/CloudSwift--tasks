
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

prompt = """
Hello! How are you doing today?
How can I help you?
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
)

print(response.text)
