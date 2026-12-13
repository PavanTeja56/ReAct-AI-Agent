
from agent.agent import run_agent


def test_weather_recovery():

    task = """
    Get the current weather in Pari.

    If the city name is invalid, check whether
    I might have meant Paris, France.

    If that correction is reasonable, retry
    using Paris.

    Report the result and mention any correction.
    """

    result = run_agent(task)

    print("\nRECOVERY RESULT:")
    print(result)


if __name__ == "__main__":
    test_weather_recovery()
