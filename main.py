from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

question = input("Ask the AI anything: ")

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input=question,
)

print("\nAI says:")
print(interaction.output_text)