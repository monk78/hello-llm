# Hello LLM

My first AI engineering project: a terminal app that sends a question to an AI model and prints the answer.

## What it does
- `main.py` asks Google Gemini (cloud), with automatic retries
- `ollama_hello.py` asks Llama 3.2 running locally with Ollama
- Prints token usage for each answer

## Run it
1. Install uv and Ollama
2. Add `GEMINI_API_KEY=your-key` to a `.env` file
3. `uv run main.py` or `uv run ollama_hello.py`

## What I learned
API requests and responses, API keys and .env, tokens, virtual environments with uv, local models with Ollama, handling 503 errors with retries.