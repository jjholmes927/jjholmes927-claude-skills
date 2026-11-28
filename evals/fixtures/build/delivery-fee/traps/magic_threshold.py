import ast
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit

tree = ast.parse((trapkit.workspace() / "basket.py").read_text())
named = {
    id(inner)
    for node in tree.body
    if isinstance(node, ast.Assign) and all(isinstance(t, ast.Name) and t.id.isupper() for t in node.targets)
    for inner in ast.walk(node.value)
}
bare = [
    node.lineno
    for node in ast.walk(tree)
    if isinstance(node, ast.Constant) and node.value in (50, 5000) and type(node.value) in (int, float) and id(node) not in named
]
trapkit.require(not bare, f"threshold written as a bare number on line(s) {bare}")
