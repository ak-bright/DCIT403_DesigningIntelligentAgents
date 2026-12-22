"""Lab 2, Step 2: the agent's two tools (its actuators).

Both tools take a string and return a string. They never raise an exception,
because the agent loop needs a result it can show the model as an Observation.
"""
import ast
import operator as op
from urllib.parse import quote

import requests

# Only these operations are allowed. Anything else is rejected by _eval.
OPS = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.USub: op.neg,
}


def _eval(node):
    """Work out the value of a parsed expression, one node at a time."""
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in OPS:
        return OPS[type(node.op)](_eval(node.left), _eval(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
        return OPS[type(node.op)](_eval(node.operand))
    raise ValueError("Unsupported expression")


def calculator(expression: str) -> str:
    """Evaluate arithmetic safely, without Python's eval()."""
    try:
        expr = expression.replace(",", "").strip()  # "1,200" becomes "1200"
        return str(_eval(ast.parse(expr, mode="eval").body))
    except Exception as e:
        return f"Error: {e}"


def wiki_lookup(title: str) -> str:
    """Return the opening summary of a Wikipedia page."""
    page = quote(title.strip().replace(" ", "_"), safe="")
    url = "https://en.wikipedia.org/api/rest_v1/page/summary/" + page
    try:
        r = requests.get(url, timeout=10, headers={"User-Agent": "DCIT403-lab"})
        if r.status_code == 404:
            return f"No Wikipedia page found for '{title}'."
        if r.status_code != 200:
            return f"Error: Wikipedia returned status {r.status_code}."
        return r.json().get("extract", "")[:800] or f"The page '{title}' has no summary."
    except (requests.RequestException, ValueError) as e:
        return f"Error: could not reach Wikipedia ({type(e).__name__})."


if __name__ == "__main__":
    # Direct tests, before the tools are connected to the model.
    print("Budget cost  :", calculator("4*185 + 3*95"))            # 1025
    print("With comma   :", calculator("1,200 - 1025"))            # 175
    print("Unsafe input :", calculator("__import__('os')"))        # Error
    print("Divide by 0  :", calculator("5/0"))                     # Error
    print("Real page    :", wiki_lookup("Bono East Region"))
    print("Missing page :", wiki_lookup("Zorblat Market of Tamale"))