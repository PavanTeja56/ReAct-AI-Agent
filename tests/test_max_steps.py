
from agent.agent import run_agent


def test_max_steps():

    task = """
    Get the current weather in Hyderabad.
    Then calculate the temperature in Fahrenheit.
    """

    result = run_agent(
        task,
        max_steps=1
    )

    print("\nMAX STEPS TEST RESULT:")
    print(result)

    assert result == "Max steps reached without completing the task."

    print("\nMaximum step limit test passed.")


if __name__ == "__main__":
    test_max_steps()
