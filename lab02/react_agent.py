"""Lab 2, Step 1: ask the model on its own, with no tools.

Writes evidence/baseline.md. You then mark each answer correct or incorrect.
"""
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from litellm import completion

load_dotenv()
MODEL = os.getenv("LLM_MODEL")
OUT = Path(__file__).parent / "evidence" / "baseline.md"

BUDGET = ("I have GHS 1,200. I want 4 bags of rice at GHS 185 each and 3 gallons of "
          "oil at GHS 95 each. How much will I have left?")
QUESTIONS = [BUDGET] * 3 + [
    "What is the capital of the Bono East Region of Ghana?",
    "In what year was the University of Ghana founded?",
]


def ask(question):
    resp = completion(
        model=MODEL,
        messages=[{"role": "user", "content": question}],
        num_retries=2,
    )
    return resp.choices[0].message.content or "(empty reply)"


if __name__ == "__main__":
    if not MODEL:
        sys.exit("LLM_MODEL is not set. Check your .env file.")
    if OUT.exists():
        sys.exit(f"{OUT} already exists. Rename or delete it to run again.")

    parts = [f"# Baseline: model without tools\n\nModel: {MODEL}\n"]
    for n, question in enumerate(QUESTIONS, start=1):
        print(f"Asking question {n} of {len(QUESTIONS)}...")
        parts.append(
            f"## {n}. {question}\n\n{ask(question)}\n\n"
            "**Correct or incorrect:** \n\n**How confident it sounded:** \n"
        )
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(parts), encoding="utf-8")
    print(f"Saved {OUT}. Now mark each answer.")