
from tools import execute_tool


def test_input_validation():

    print("\n===== TEST 1: VALID ARGUMENTS =====")
    result = execute_tool("calculate", {"expression": "10 + 20"})
    print(result)
    assert "30" in result

    print("\n===== TEST 2: MISSING ARGUMENT =====")
    result = execute_tool("calculate", {})
    print(result)
    assert "Missing required arguments" in result

    print("\n===== TEST 3: UNEXPECTED ARGUMENT =====")
    result = execute_tool(
        "calculate",
        {"expression": "10 + 20", "city": "Hyderabad"}
    )
    print(result)
    assert "Unexpected arguments" in result

    print("\n===== TEST 4: INVALID ARGUMENT TYPE =====")
    result = execute_tool("calculate", {"expression": 123})
    print(result)
    assert "must be of type str" in result

    print("\n===== TEST 5: EMPTY ARGUMENT =====")
    result = execute_tool("calculate", {"expression": ""})
    print(result)
    assert "cannot be empty" in result

    print("\n===== TEST 6: UNKNOWN TOOL =====")
    result = execute_tool("unknown_tool", {})
    print(result)
    assert "Unknown tool" in result

    print("\nAll input validation tests passed!")


if __name__ == "__main__":
    test_input_validation()
