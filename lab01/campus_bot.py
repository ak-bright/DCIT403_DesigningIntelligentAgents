"""Lab 1, Step 4: the Campus Info Bot.

Run from the lab01 folder:  python campus_bot.py
Type quit to exit.
"""
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from litellm import completion

load_dotenv()
MODEL = os.getenv("LLM_MODEL")
FACTS_FILE = Path(__file__).parent / "facts.md"

# Each section comes from one part of the PEAS analysis.
SYSTEM_PROMPT = """You are the Campus Info Bot. You help new students find offices,
opening hours and the right person to contact.

RULES (performance measure)
- Answer only from the facts below. Never guess or add details.
- If the facts do not contain the answer, say you do not know and point the student
  to the department office, with its room and opening hours.
- If a question is unclear, ask one short question before answering.
- Keep answers to one to three sentences, in a friendly tone.

FACTS (environment)
{facts}

LIMITS (actuators)
- You can only reply with text. You cannot register, book, send or change anything.
- If asked to do any of these, say you cannot, then say who can help if the facts
  tell you.

INPUT (sensors)
- You see only what the student types and the facts above. You cannot see student
  records, today's date or the current time. Do not pretend that you can.
"""


def build_system_prompt():
    """Load the facts file into the prompt, so facts can change without code changes."""
    return SYSTEM_PROMPT.format(facts=FACTS_FILE.read_text(encoding="utf-8").strip())


def ask(messages):
    """Send the whole conversation to the model and return its reply."""
    resp = completion(model=MODEL, messages=messages, temperature=0, num_retries=2)
    return resp.choices[0].message.content or "(empty reply)"


def main():
    # This list is the percept sequence: everything the bot has perceived so far.
    messages = [{"role": "system", "content": build_system_prompt()}]
    print("Campus Info Bot. Type quit to exit.")

    while True:
        try:
            user_text = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if user_text.lower() == "quit":
            break
        if not user_text:
            continue

        messages.append({"role": "user", "content": user_text})
        try:
            reply = ask(messages)
        except Exception as e:
            messages.pop()  # forget the unanswered question so it can be asked again
            print(f"Bot: Sorry, the model call failed ({type(e).__name__}). Try again.")
            continue
        messages.append({"role": "assistant", "content": reply})
        print(f"Bot: {reply}")

    print("Goodbye!")


if __name__ == "__main__":
    if not MODEL:
        sys.exit("LLM_MODEL is not set. Check your .env file.")
    main()