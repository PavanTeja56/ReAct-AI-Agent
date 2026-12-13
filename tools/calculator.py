
import ast
import operator
import math


OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}


def evaluate(expression):
    """Safely evaluate mathematical expressions."""

    if isinstance(expression, ast.Constant):
        if type(expression.value) not in (int, float):
            raise ValueError("Only numbers are allowed.")
        return expression.value

    if isinstance(expression, ast.BinOp):
        op_type = type(expression.op)

        if op_type not in OPERATORS:
            raise ValueError("Operator not supported.")

        left = evaluate(expression.left)
        right = evaluate(expression.right)

        if isinstance(expression.op, ast.Pow):
            if abs(right) > 100:
                raise ValueError("Exponent too large.")

        return OPERATORS[op_type](left, right)

    if isinstance(expression, ast.UnaryOp):
        if isinstance(expression.op, ast.USub):
            return -evaluate(expression.operand)

        if isinstance(expression.op, ast.UAdd):
            return evaluate(expression.operand)

    raise ValueError("Invalid mathematical expression.")


def calculate(expression: str) -> str:
    """Calculate a mathematical expression."""

    try:
        if len(expression) > 200:
            return "Error: Expression is too long."

        tree = ast.parse(expression, mode="eval")

        if len(list(ast.walk(tree))) > 100:
            return "Error: Expression is too complex."

        result = evaluate(tree.body)

        return f"Calculation result: {result}"

    except Exception as e:
        return f"Calculation error: {str(e)}"


if __name__ == "__main__":
    print(calculate("25 * 45"))
    print(calculate("(100 + 50) / 3"))
    print(calculate("2 ** 5"))
