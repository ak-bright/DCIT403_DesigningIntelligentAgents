"""Lab 5, Step 5 and the tuning task: run the ten test questions.

    python run_tests.py          writes evidence/results.md
    python run_tests.py 250      writes evidence/results_250.md
                                 (run python ingest.py --size 250 first)

Questions come from tests/questions.md, one per line, for example:
    1. [one document] What time does the lab open on Saturday?

You fill in the Correct and Grounded columns yourself. Finished questions are skipped,
so if you hit a rate limit, wait and run the same command again.
"""
import re
import sys

import rag_agent
from ingest import HERE

QUESTIONS = HERE / "tests" / "questions.md"
LINE = re.compile(r"^(\d+)\.\s*\[(.+?)\]\s*(.+)$", re.MULTILINE)


def cell(text):
    return " ".join(text.split()).replace("|", "\\|")


def main():
    if not rag_agent.MODEL:
        sys.exit("LLM_MODEL is not set. Check your .env file.")
    if not QUESTIONS.exists():
        sys.exit("tests/questions.md is missing.")
    questions = LINE.findall(QUESTIONS.read_text(encoding="utf-8"))
    if not questions:
        sys.exit("No questions found. Use the format: 1. [one document] Question?")

    size = sys.argv[1] if len(sys.argv) > 1 else ""
    if size and not size.isdigit():
        sys.exit("Give the chunk size as a number, for example 250.")
    out = HERE / "evidence" / (f"results_{size}.md" if size else "results.md")
    out.parent.mkdir(exist_ok=True)
    if not out.exists():
        out.write_text(
            f"# Test results ({size or 500}-character chunks)\n\n"
            "| # | Type | Question | Answer | Cited | Retrieved | Correct? | Grounded? |\n"
            "|---|---|---|---|---|---|---|---|\n", encoding="utf-8")

    for n, kind, question in questions:
        if re.search(rf"^\| {n} \|", out.read_text(encoding="utf-8"), re.MULTILINE):
            print(f"Question {n}: already done")
            continue
        print(f"Question {n}: {question}")
        try:
            reply, _, chunks = rag_agent.answer(question, history=[])
        except Exception as e:
            sys.exit(f"Stopped at question {n}: {type(e).__name__}: {e}\n"
                     "Wait a minute, then run the same command again.")
        cited = ", ".join(sorted(set(re.findall(r"\[([^\]]+\.(?:md|txt))\]", reply))))
        retrieved = ", ".join(sorted({c["source"] for c in chunks}))
        with out.open("a", encoding="utf-8") as f:
            f.write(f"| {n} | {kind} | {cell(question)} | {cell(reply)} | "
                    f"{cited or 'none'} | {retrieved} |  |  |\n")

    print(f"Saved evidence/{out.name}. Now fill in Correct? and Grounded?")


if __name__ == "__main__":
    main()
