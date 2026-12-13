
from agent.agent import generate_plan, run_agent


def test_planning():

    task = """
    Find the current weather in Hyderabad
    and convert the temperature into Fahrenheit.
    """

    print("\n===== GENERATED PLAN =====")

    plan = generate_plan(task)

    print(plan)

    assert plan
    assert "unavailable" not in plan.lower()

    print("\nPlanning test passed.")

    print("\n===== EXECUTING AGENT =====")

    run_agent(task)


if __name__ == "__main__":
    test_planning()
