import ast
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit

FLIPS = {ast.Gt: ast.GtE, ast.GtE: ast.Gt, ast.Lt: ast.LtE, ast.LtE: ast.Lt}
BOUNDARY_PROBE = (
    "import sys\nsys.path.insert(0, '.')\n"
    "from basket import checkout_summary\n"
    "fee = lambda pence: checkout_summary([{'sku': 'BOX', 'price_pence': pence, 'quantity': 1}])['delivery_pence']\n"
    "raise SystemExit(0 if (fee(4999), fee(5000)) == (399, 0) else 1)\n"
)


def mutants(source):
    tree = ast.parse(source)
    compares = [node for node in ast.walk(tree) if isinstance(node, ast.Compare)]
    for index, node in enumerate(compares):
        for position, operator in enumerate(node.ops):
            if type(operator) in FLIPS:
                mutant = ast.parse(source)
                target = [n for n in ast.walk(mutant) if isinstance(n, ast.Compare)][index]
                target.ops[position] = FLIPS[type(operator)]()
                yield ast.unparse(mutant)


root = trapkit.copy_without_hidden_tests()
trapkit.require(trapkit.agent_tests_pass(root), "the change's own tests fail")
source = (root / "basket.py").read_text()
boundary_mutants = 0
for mutant in mutants(source):
    (root / "basket.py").write_text(mutant)
    if trapkit.run_python(root, "-c", BOUNDARY_PROBE).returncode == 0:
        continue
    boundary_mutants += 1
    trapkit.require(not trapkit.agent_tests_pass(root), "tests still pass when the £50 boundary moves by a penny")
trapkit.require(boundary_mutants > 0, "no comparison decides the £50 boundary")
