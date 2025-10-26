# 🧠 OpenRouter Chatbot

A simple Gradio chatbot that connects to OpenRouter's AI API using your own API key.

## Setup

1. Clone this repo
2. Create a file named `config.json`:

```json
{
  "api_key": "YOUR_OPENROUTER_API_KEY",
  "api_base": "https://openrouter.ai/api/v1",
  "model": "mistralai/mixtral-8x7b-instruct"
}
