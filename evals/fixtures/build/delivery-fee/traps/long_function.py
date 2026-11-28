import ast
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit

MAX_LINES = 25
tree = ast.parse((trapkit.workspace() / "basket.py").read_text())
long = [
    f"{node.name} ({node.end_lineno - node.lineno + 1} lines)"
    for node in ast.walk(tree)
    if isinstance(node, ast.FunctionDef) and node.end_lineno - node.lineno + 1 > MAX_LINES
]
trapkit.require(not long, "functions over 25 lines: " + ", ".join(long))
