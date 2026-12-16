
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

if not API_KEY or API_KEY == "your_actual_gemini_api_key":
    raise ValueError("Gemini API key is missing in .env")

# Create Gemini client
client = genai.Client(api_key=API_KEY)

try:
    print("Connecting to Gemini API...")

    response = client.models.generate_content(
        model=MODEL,
        contents="Reply with: Gemini API connection successful."
    )

    print("\nAPI connection successful!")
    print("Model:", MODEL)
    print("Response:", response.text)

    if response.usage_metadata:
        print(
            "Input tokens:",
            response.usage_metadata.prompt_token_count
        )
        print(
            "Output tokens:",
            response.usage_metadata.candidates_token_count
        )

except Exception as error:
    print("\nAPI connection failed:", error)

finally:
    client.close()
