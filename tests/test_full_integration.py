
from agent.agent import run_agent


def test_weather():
    print("\n===== TEST 1: WEATHER =====")

    result = run_agent(
        "Get the current weather in Hyderabad."
    )

    print("\nRESULT:", result)
    assert result


def test_web_search():
    print("\n===== TEST 2: WEB SEARCH =====")

    result = run_agent(
        "Search the web for the official Python website "
        "and provide its URL."
    )

    print("\nRESULT:", result)
    assert result


def test_python_execution():
    print("\n===== TEST 3: PYTHON EXECUTION =====")

    result = run_agent(
        "Use the Python execution tool to calculate "
        "the factorial of 6."
    )

    print("\nRESULT:", result)
    assert result


def test_file_reader():
    print("\n===== TEST 4: FILE READER =====")

    result = run_agent(
        "Read data/sample.txt and summarize its contents."
    )

    print("\nRESULT:", result)
    assert result


def test_calculator():
    print("\n===== TEST 5: CALCULATOR =====")

    result = run_agent(
        "Use the calculator tool to calculate "
        "(125 * 48) + 250."
    )

    print("\nRESULT:", result)
    assert result


def test_sequential_tools():
    print("\n===== TEST 6: SEQUENTIAL TOOL EXECUTION =====")

    result = run_agent(
        "Get the current temperature in Hyderabad "
        "using the weather tool. Then use the calculator "
        "tool to convert Celsius into Fahrenheit. "
        "Report both temperatures."
    )

    print("\nRESULT:", result)
    assert result


if __name__ == "__main__":

    test_weather()
    test_web_search()
    test_python_execution()
    test_file_reader()
    test_calculator()
    test_sequential_tools()

    print("\n========================================")
    print("ALL INTEGRATION TESTS COMPLETED")
    print("========================================")
