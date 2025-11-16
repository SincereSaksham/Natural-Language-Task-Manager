from dotenv import load_dotenv
import os
from google import genai

# Load .env variables
load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Hello! Test successful?"
)

print(response.text)
