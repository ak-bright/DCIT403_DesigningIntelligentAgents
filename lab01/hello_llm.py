"""Lab 1, Step 2: your first LLM call.

    python hello_llm.py      temperature 0 (run three times)
    python hello_llm.py 1    temperature 1 (run three times)
"""
import os
import sys

from dotenv import load_dotenv
from litellm import completion

load_dotenv()
MODEL = os.getenv("LLM_MODEL")

if not MODEL:
    sys.exit("LLM_MODEL is not set. Check your .env file.")

temperature = float(sys.argv[1]) if len(sys.argv) > 1 else 0

resp = completion(
    model=MODEL,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "In one sentence, what is an intelligent agent?"},
    ],
    temperature=temperature,
)

print(f"Temperature: {temperature}")
print(resp.choices[0].message.content)
print("Prompt tokens    :", resp.usage.prompt_tokens)
print("Completion tokens:", resp.usage.completion_tokens)