"""Lab 4, Step 5: run every test complaint with and without the skill.

    python run_tests.py        saves replies in evidence/replies_v1/
    python run_tests.py v2     after you revise SKILL.md (skill replies only)

Finished cases are skipped, so if you hit a rate limit, wait and run it again.
You judge the replies and fill in evidence/before_after.md yourself.
"""
import re
import sys

import workflow

COMPLAINTS = workflow.HERE / "tests" / "complaints.md"
TABLE = workflow.EVIDENCE / "before_after.md"


def load_complaints():
    """Read '## 1. Title' headings, each followed by the complaint text."""
    text = COMPLAINTS.read_text(encoding="utf-8")
    parts = re.split(r"^## (\d+)\. (.+)$", text, flags=re.MULTILINE)[1:]
    return [(int(parts[i]), parts[i + 1].strip(), parts[i + 2].strip())
            for i in range(0, len(parts), 3)]


def section(title, use_skill, complaint):
    workflow.USE_SKILL = use_skill
    state, _ = workflow.run_case(complaint)
    return (f"## {title}\n\n"
            f"- Category: {state['category']}\n- Sentiment: {state['sentiment']}\n"
            f"- Revisions: {state['revisions']}\n- Final check: {state['verdict']}\n\n"
            f"{state['reply']}\n")


def main():
    if not workflow.MODEL:
        sys.exit("LLM_MODEL is not set. Check your .env file.")
    version = sys.argv[1] if len(sys.argv) > 1 else "v1"
    if not re.fullmatch(r"v\d+", version):
        sys.exit("Use a version such as v1 or v2.")

    cases = load_complaints()
    out = workflow.EVIDENCE / f"replies_{version}"
    out.mkdir(parents=True, exist_ok=True)

    if not TABLE.exists():
        rows = "\n".join(f"| {n}. {title} |  |  |  |" for n, title, _ in cases)
        TABLE.write_text("# Before and after the skill\n\n"
                         "| Case | Baseline OK? | Skill OK? | Note |\n"
                         f"|---|---|---|---|\n{rows}\n", encoding="utf-8")

    for n, title, complaint in cases:
        path = out / f"case_{n}.md"
        if path.exists():
            print(f"Case {n}: already done")
            continue
        print(f"Case {n}: {title}")
        text = f"# Case {n}: {title}\n\n> {' '.join(complaint.split())}\n\n"
        try:
            if version == "v1":
                text += section("Baseline (no skill)", False, complaint) + "\n"
            text += section(f"With skill ({version})", True, complaint)
        except Exception as e:
            sys.exit(f"Stopped at case {n}: {type(e).__name__}: {e}\n"
                     "Wait a minute, then run the same command again.")
        path.write_text(text, encoding="utf-8")

    print(f"Done. Read evidence/replies_{version}/ and fill in evidence/before_after.md.")


if __name__ == "__main__":
    main()
