
from tools import execute_tool


def test_unknown_tool():

    print("\nTEST 1: UNKNOWN TOOL")

    result = execute_tool(
        "unknown_tool",
        {}
    )

    print(result)

    assert "Unknown tool" in result


def test_invalid_arguments():

    print("\nTEST 2: INVALID ARGUMENTS")

    result = execute_tool(
        "calculate",
        {}
    )

    print(result)

    assert "Error" in result


def test_invalid_expression():

    print("\nTEST 3: INVALID EXPRESSION")

    result = execute_tool(
        "calculate",
        {"expression": "10 / 0"}
    )

    print(result)

    assert "error" in result.lower()


if __name__ == "__main__":

    test_unknown_tool()
    test_invalid_arguments()
    test_invalid_expression()

    print("\nAll error-handling tests passed.")
