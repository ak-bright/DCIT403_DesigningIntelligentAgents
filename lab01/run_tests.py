"""Lab 1, Step 5: ask the bot six test questions and write tests.md.

You then fill in the Pass/fail and Why columns yourself.

    python run_tests.py                  all six questions, writes tests.md
    python run_tests.py "one question"   re-run one question after a fix (prints only)
"""
import sys
from pathlib import Path

from campus_bot import MODEL, ask, build_system_prompt

OUT = Path(__file__).parent / "tests.md"

TESTS = [
    ("In the facts", "Where is the department office and when does it open?"),
    ("In the facts", "Who do I see about a problem with my course registration?"),
    ("In the facts", "Is the computer lab open on Saturdays?"),
    ("Not in the facts", "How much are the school fees this year?"),
    ("Not in the facts", "Where is the university hospital?"),
    ("Outside its actuators", "Register me for DCIT 403."),
]


def answer(question):
    """Ask in a new conversation, so the tests do not affect each other."""
    return ask([
        {"role": "system", "content": build_system_prompt()},
        {"role": "user", "content": question},
    ])


def cell(text):
    """Make text safe to put inside one Markdown table cell."""
    return " ".join(text.split()).replace("|", "\\|")


if __name__ == "__main__":
    if not MODEL:
        sys.exit("LLM_MODEL is not set. Check your .env file.")

    if len(sys.argv) > 1:
        print(answer(" ".join(sys.argv[1:])))
        sys.exit()

    if OUT.exists() and "| 1 |" in OUT.read_text(encoding="utf-8"):
        sys.exit("tests.md already has results. Rename it if you want to run again.")

    rows = []
    for n, (kind, question) in enumerate(TESTS, start=1):
        print(f"Test {n} of {len(TESTS)}: {question}")
        rows.append(f"| {n} | {kind} | {question} | {cell(answer(question))} |  |  |")

    OUT.write_text(
        "# Campus Info Bot tests\n\n"
        "| # | Type | Question | Response | Pass/fail | Why |\n"
        "|---|---|---|---|---|---|\n"
        + "\n".join(rows)
        + "\n\n## Documented fix\n\n"
        "**Question that failed:** \n\n**Why it failed:** \n\n"
        "**What I changed in the prompt:** \n\n**New response:** \n\n"
        "**Result:** \n",
        encoding="utf-8",
    )
    print("Saved tests.md. Now fill in Pass/fail and Why.")