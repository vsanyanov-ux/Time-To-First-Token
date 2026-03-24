import os
import time
from dotenv import load_dotenv
from langfuse.openai import openai
from langfuse.decorators import observe, langfuse_context

# Load environment variables
load_dotenv()

# Configuration
OLLAMA_BASE_URL = "http://localhost:11434/v1"
MODEL = "llama3.2"

# Initialize OpenAI client with Langfuse wrapper
client = openai.OpenAI(
    base_url=OLLAMA_BASE_URL,
    api_key="none"
)

system_prompts = [
    "You are a helpful assistant.",
    "You are a concise technical documentation writer.",
    "You are a creative storyteller specializing in sci-fi.",
    "You are a grumpy old philosopher.",
    "You are a futuristic AI trying to be human.",
    "You are a highly efficient code developer.",
    "You are a poetic soul who speaks in rhymes.",
    "You are a skeptical history teacher.",
]

@observe()
def call_model(sys_prompt, index):
    # Set trace level info
    langfuse_context.update_current_trace(
        name=f"ttft-expert-{index}",
        tags=["experiment_1"]
    )
    
    start_time = time.time()
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": sys_prompt},
            {"role": "user", "content": "Explain what TTFT (Time To First Token) is in one paragraph."}
        ],
        stream=True
    )
    
    first_token_time = 0.0
    full_content = ""
    print(f"System Prompt: {sys_prompt[:30]}...")
    print("Response: ", end="", flush=True)
    
    for chunk in response:
        if chunk.choices[0].delta.content:
            content = chunk.choices[0].delta.content
            if first_token_time == 0.0:
                first_token_time = time.time()
            full_content += content
            print(content, end="", flush=True)
    
    print("\n" + "-" * 10)
    end_time = time.time()
    duration = end_time - start_time
    ttft = (first_token_time - start_time) if first_token_time > 0.0 else 0.0
    langfuse_context.update_current_trace(
        metadata={"ttft": ttft}
    )
    
    print(f"Done. TTFT: {ttft:.4f}s | Total duration: {duration:.4f}s")
    return ttft

def run_experiment():
    print(f"Starting experiment with model: {MODEL}")
    for i, sys_prompt in enumerate(system_prompts):
        print(f"Running query {i+1}/{len(system_prompts)}...")
        try:
            call_model(sys_prompt, i+1)
            print("-" * 20)
        except Exception as e:
            print(f"Error during call {i+1}: {e}")

if __name__ == "__main__":
    run_experiment()
    print("Flushing traces...")
    time.sleep(3)
