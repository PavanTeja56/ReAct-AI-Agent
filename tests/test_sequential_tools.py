
from agent.agent import run_agent


def test_sequential_execution():

    task = """
    Get the current weather in Hyderabad.

    After receiving the temperature in Celsius,
    use the calculator tool to convert that exact
    temperature into Fahrenheit.

    Formula:
    Fahrenheit = (Celsius * 9/5) + 32

    Use the weather result before performing
    the calculation.
    """

    run_agent(task)


if __name__ == "__main__":
    test_sequential_execution()
