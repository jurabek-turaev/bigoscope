
import ast

from bigoscope.complexity import Complexity

O1 = Complexity()
N = Complexity(1, 0)


def is_constant_range(iter_node: ast.expr) -> bool:
    return (
        isinstance(iter_node, ast.Call)
        and isinstance(iter_node.func, ast.Name)
        and iter_node.func.id == "range"
        and len(iter_node.args) == 1
        and isinstance(iter_node.args[0], ast.Constant)
    )


def loop_count(iter_node: ast.expr) -> Complexity:
    """How many times does `for ... in <iter_node>` run?"""
    if is_constant_range(iter_node):
        return O1
    return N


def analyze(node: ast.AST) -> Complexity:
    total = O1
    for child in ast.iter_child_nodes(node):
        total = total + analyze(child)

    if isinstance(node, ast.For):
        return loop_count(node.iter) * total
    return total


def analyze_functions(tree: ast.Module) -> list[tuple[str, Complexity]]:
    results: list[tuple[str, Complexity]] = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            results.append((node.name, analyze(node)))
    return results
