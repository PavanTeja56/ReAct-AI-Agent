
from tools import execute_tool
from tools.schemas import TOOL_SCHEMAS


def test_all_tools():

    print("\n===== TOOL 1: WEATHER =====")
    print(execute_tool(
        "get_weather",
        {"city": "Hyderabad"}
    ))

    print("\n===== TOOL 2: WEB SEARCH =====")
    print(execute_tool(
        "search_web",
        {"query": "Python programming language"}
    ))

    print("\n===== TOOL 3: PYTHON EXECUTION =====")
    print(execute_tool(
        "run_python_code",
        {"code": "factorial(5)"}
    ))

    print("\n===== TOOL 4: FILE READER =====")
    print(execute_tool(
        "read_file",
        {"filepath": "sample.txt"}
    ))

    print("\n===== TOOL 5: CALCULATOR =====")
    print(execute_tool(
        "calculate",
        {"expression": "25 * 45"}
    ))

    print("\n===== JSON SCHEMA VERIFICATION =====")
    print("Total schemas:", len(TOOL_SCHEMAS))

    assert len(TOOL_SCHEMAS) == 5

    print("All five tool schemas registered successfully.")


if __name__ == "__main__":
    test_all_tools()
