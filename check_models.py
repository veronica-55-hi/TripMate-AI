
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env")

client = Groq(api_key=api_key)

models = client.models.list()

print("\n========== AVAILABLE GROQ MODELS ==========\n")

for model in models.data:
    if model.active:
        print(f"Model ID: {model.id}")
        print(f"Owned by: {model.owned_by}")
        print(f"Context window: {model.context_window}")
        print("-" * 50)

print("\nTotal models:", len(models.data))
