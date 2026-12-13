
from agent.agent import run_agent


def test_single_tool():

    print("\n\nTEST 1: SINGLE TOOL")

    run_agent(
        "Get the current weather in Rajahmundry."
    )


def test_multiple_tools():

    print("\n\nTEST 2: MULTIPLE TOOLS")

    run_agent(
        """
        Find the current weather in Hyderabad
        and calculate 25 * 45.
        """
    )


def test_direct_answer():

    print("\n\nTEST 3: DIRECT ANSWER")

    run_agent(
        "What is an AI agent? Answer in two sentences."
    )


if __name__ == "__main__":

    test_single_tool()

    test_multiple_tools()

    test_direct_answer()
