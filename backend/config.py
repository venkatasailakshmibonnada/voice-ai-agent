import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Optional (since you're not using OpenAI now)
# if not OPENAI_API_KEY:
#     print("Warning: API KEY NOT FOUND")