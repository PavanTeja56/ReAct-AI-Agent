
import ast
import math
import operator


ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

ALLOWED_FUNCTIONS = {
    "sqrt": math.sqrt,
    "factorial": math.factorial,
    "ceil": math.ceil,
    "floor": math.floor,
    "abs": abs,
    "round": round,
}


def evaluate_node(node):
    """Evaluate only explicitly allowed Python AST nodes."""

    if isinstance(node, ast.Constant):
        if type(node.value) not in (int, float):
            raise ValueError("Only numeric constants are allowed.")
        return node.value

    if isinstance(node, ast.BinOp):
        operator_type = type(node.op)

        if operator_type not in ALLOWED_OPERATORS:
            raise ValueError("Operator not allowed.")

        left = evaluate_node(node.left)
        right = evaluate_node(node.right)

        if isinstance(node.op, ast.Pow) and abs(right) > 100:
            raise ValueError("Exponent too large.")

        return ALLOWED_OPERATORS[operator_type](left, right)

    if isinstance(node, ast.UnaryOp):
        operator_type = type(node.op)

        if operator_type not in ALLOWED_OPERATORS:
            raise ValueError("Unary operator not allowed.")

        return ALLOWED_OPERATORS[operator_type](
            evaluate_node(node.operand)
        )

    if isinstance(node, ast.Call):
        if not isinstance(node.func, ast.Name):
            raise ValueError("Invalid function call.")

        function_name = node.func.id

        if function_name not in ALLOWED_FUNCTIONS:
            raise ValueError("Function not allowed.")

        if node.keywords:
            raise ValueError("Keyword arguments are not allowed.")

        args = [evaluate_node(arg) for arg in node.args]

        return ALLOWED_FUNCTIONS[function_name](*args)

    raise ValueError("Unsupported Python expression.")


def run_python_code(code: str) -> str:
    """Execute a restricted Python mathematical expression."""

    try:
        tree = ast.parse(code, mode="eval")

        if len(list(ast.walk(tree))) > 100:
            return "Error: Expression is too complex."

        result = evaluate_node(tree.body)

        return f"Execution result: {result}"

    except Exception as e:
        return f"Execution error: {str(e)}"


if __name__ == "__main__":
    print(run_python_code("10 + 20 * 5"))
    print(run_python_code("factorial(5)"))
    print(run_python_code("sqrt(144)"))
