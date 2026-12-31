import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai


env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

api_key = os.getenv("GEMINI_API_KEY")


client = genai.Client(api_key=api_key)


response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain Shona sculpture in three sentences."
)

print(response.text)