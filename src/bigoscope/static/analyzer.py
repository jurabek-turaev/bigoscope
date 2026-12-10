import ast

from bigoscope.complexity import Complexity

O1 = Complexity()
N = Complexity(1, 0)
LOG = Complexity(0, 1)
LINEAR_OPS = (ast.Add, ast.Sub)
LOG_OPS = (ast.Mult, ast.Div, ast.FloorDiv, ast.RShift, ast.LShift)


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


def names_in(expr: ast.expr) -> set[str]:
    """All variable names used inside an expression"""
    return {node.id for node in ast.walk(expr) if isinstance(node, ast.Name)}


def while_count(node: ast.While) -> Complexity:
    """How many times does `while <test>: <body>` run?"""
    loop_vars = names_in(node.test)
    for stmt in node.body:
        if (
            isinstance(stmt, ast.AugAssign)
            and isinstance(stmt.target, ast.Name)
            and stmt.target.id in loop_vars
        ):
            if isinstance(stmt.op, LOG_OPS):
                return LOG
            if isinstance(stmt.op, LINEAR_OPS):
                return N
    return N


def analyze(node: ast.AST) -> Complexity:
    total = O1
    for child in ast.iter_child_nodes(node):
        total = total + analyze(child)

    if isinstance(node, ast.For):
        return loop_count(node.iter) * total
    if isinstance(node, ast.While):
        return while_count(node) * total
    return total


def analyze_functions(tree: ast.Module) -> list[tuple[str, Complexity]]:
    results: list[tuple[str, Complexity]] = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            results.append((node.name, analyze(node)))
    return results
