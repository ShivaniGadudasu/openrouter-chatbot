import json
import openai
import gradio as gr

# Load config.json
with open("config.json") as f:
    config = json.load(f)

# Set API credentials
openai.api_key = config["api_key"]
openai.api_base = config.get("api_base", "https://openrouter.ai/api/v1")
model = config.get("model", "mistralai/mixtral-8x7b-instruct")

# Conversation memory
chat_history = [{"role": "system", "content": "You are a helpful assistant."}]

# GPT Call
def ask_gpt(user_input):
    chat_history.append({"role": "user", "content": user_input})
    response = openai.ChatCompletion.create(
        model=model,
        messages=chat_history
    )
    reply = response.choices[0].message.content
    chat_history.append({"role": "assistant", "content": reply})
    return reply

# Gradio Interface
iface = gr.Interface(
    fn=ask_gpt,
    inputs=gr.Textbox(lines=10, placeholder="Ask something..."),
    outputs=gr.Textbox(lines=10, label="Response"),
    title="OpenRouter Chatbot",
    description="Talk to a free AI model using OpenRouter and your API key."
)

if __name__ == "__main__":
    iface.launch()
