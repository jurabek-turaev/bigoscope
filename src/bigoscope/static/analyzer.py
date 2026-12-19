import ast

from bigoscope.complexity import LOG, O1, Complexity, N
from bigoscope.static.builtins_table import FUNCTION_COSTS, METHOD_COSTS

LINEAR_OPS = (ast.Add, ast.Sub)
LOG_OPS = (ast.Mult, ast.Div, ast.FloorDiv, ast.RShift, ast.LShift)
MEMBERSHIP_OPS = (ast.In, ast.NotIn)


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


def update_op(stmt: ast.stmt, loop_vars: set[str]) -> ast.operator | None:
    """Operator of `i //= 2` or `i = i // 2` when i is a loop variable."""
    if (
        isinstance(stmt, ast.AugAssign)
        and isinstance(stmt.target, ast.Name)
        and stmt.target.id in loop_vars
    ):
        return stmt.op
    if (
        isinstance(stmt, ast.Assign)
        and len(stmt.targets) == 1
        and isinstance(stmt.targets[0], ast.Name)
        and stmt.targets[0].id in loop_vars
        and isinstance(stmt.value, ast.BinOp)
        and isinstance(stmt.value.left, ast.Name)
        and stmt.value.left.id == stmt.targets[0].id
    ):
        return stmt.value.op
    return None


def while_count(node: ast.While) -> Complexity:
    """How many times does `while <test>: <body>` run?"""
    loop_vars = names_in(node.test)
    for stmt in node.body:
        op = update_op(stmt, loop_vars)
        if isinstance(op, LOG_OPS):
            return LOG
        if isinstance(op, LINEAR_OPS):
            return N
    return N


def call_cost(node: ast.Call) -> Complexity:
    """Cost of the call itself, not counting its arguments."""
    if isinstance(node.func, ast.Name):
        return FUNCTION_COSTS.get(node.func.id, O1)
    if isinstance(node.func, ast.Attribute):
        return METHOD_COSTS.get(node.func.attr, O1)
    return O1


def compare_cost(node: ast.Compare) -> Complexity:
    """`x in xs` scans xs. We can't know its type, so assume a list: O(n)."""
    if any(isinstance(op, MEMBERSHIP_OPS) for op in node.ops):
        return N
    return O1


def analyze(node: ast.AST) -> Complexity:
    if isinstance(node, ast.For):
        body = O1
        for stmt in node.body:
            body = body + analyze(stmt)
        return analyze(node.iter) + loop_count(node.iter) * body

    total = O1

    for child in ast.iter_child_nodes(node):
        total = total + analyze(child)

    if isinstance(node, ast.While):
        return while_count(node) * total
    if isinstance(node, ast.Call):
        return call_cost(node) + total
    if isinstance(node, ast.Compare):
        return compare_cost(node) + total
    return total


def analyze_functions(tree: ast.Module) -> list[tuple[str, Complexity]]:
    results: list[tuple[str, Complexity]] = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            results.append((node.name, analyze(node)))
    return results
