import time

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

MODEL = "gemini-3.8-flash"

client = genai.Client(http_options=types.HttpOptions(timeout=30000))

question = input("Ask the AI anything: ")

for attempt in range(1, 6):
    try:
        print(f"Sending to Gemini (try {attempt} of 5)...")
        response = client.models.generate_content(model=MODEL, contents=question)
        break
    except Exception as error:
        print(f"  Failed: {error}")
        if attempt == 5:
            print("Gemini is still busy. Try again in a few minutes.")
            raise SystemExit(1)
        wait = 2 ** attempt
        print(f"  Waiting {wait} seconds, then trying again...")
        time.sleep(wait)

print("\nAI says:")
print(response.text)

usage = response.usage_metadata
print("\n--- Token usage ---")
print(f"Your question: {usage.prompt_token_count} tokens")
print(f"The answer:    {usage.candidates_token_count} tokens")
print(f"Total:         {usage.total_token_count} tokens")