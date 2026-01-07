import os
from dotenv import load_dotenv
from openai import OpenAI
import gradio as gr
load_dotenv()


OLLAMA_BASE_URL = "http://localhost:11434/v1"
openai_api_key = os.getenv("OPENAI_API_KEY")

#check the api key is loaded
if not openai_api_key:
    raise ValueError("OPENAI_API_KEY is not set")

print("OPENAI_API_KEY is loaded")

def main():
    print("Gradio main function will be executed")

def gradio_test(prompt):
    ollama = OpenAI(base_url=OLLAMA_BASE_URL, api_key=openai_api_key)
    response = ollama.chat.completions.create(
        model="llama3.2:1b",
        messages=[{"role": "system", "content":"you are a helpful assitant"},
                  {"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    main()

    gr.Interface(
    fn=gradio_test,
    inputs="textbox", #below is another way to define input/output with more options
    outputs=gr.Textbox(label="Ollama LLM Response", lines=3, autoscroll=False),
    flagging_mode="never",
    title="Gradio LLM Interface",
    description="Gradio interface that calls ollama model on your input text.").launch(inbrowser=True)