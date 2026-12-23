from ollama import chat

question = input("Ask the local AI anything: ")

print("Thinking...")

response = chat(
    model="llama3.2",
    messages=[{"role": "user", "content": question}],
)

print("\nAI says:")
print(response.message.content)
print("\n--- Token count ---")
print("Your question:", response.prompt_eval_count, "tokens")
print("AI's answer:", response.eval_count, "tokens")
