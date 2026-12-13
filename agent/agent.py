
from google.genai import types

from config.gemini_client import client, MODEL_NAME
from config.gemini_tools import create_gemini_tools
from config.logger import logger
from tools import execute_tool


MAX_STEPS = 10
MAX_TOOL_RETRIES = 2


SYSTEM_INSTRUCTION = """
You are a helpful AI agent that solves tasks using available tools.

Rules:
1. Understand the user's request.
2. Select appropriate tools when necessary.
3. Use tool arguments correctly.
4. You may call multiple tools when required.
5. Use tool observations to decide the next action.
6. Never invent tool results.
7. Provide a clear final answer when the task is complete.
8. If no tool is needed, answer directly.

TOOL ERROR RECOVERY:
9. Carefully inspect every tool observation.
10. If a tool returns an error, identify the cause.
11. If the error is recoverable, try an alternative approach.
12. Correct obvious spelling mistakes when the intended input is clear.
13. Never repeat the same failed tool call unnecessarily.
14. Retry a failing tool at most two times.
15. If recovery is unsuccessful, explain the failure instead of inventing results.
"""


def generate_plan(task: str) -> str:
    """Generate a high-level execution plan using Gemini."""

    planning_prompt = f"""
Create a short execution plan for the following task.

Identify:
- What needs to be accomplished.
- Which tools may be required.
- The order in which operations should happen.

Do not execute any tools.
Return only the numbered plan.

User task:
{task}
"""

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=planning_prompt
        )

        plan = response.text

        if not plan:
            return "No execution plan generated."

        return plan

    except Exception as e:
        logger.error("Planning failed: %s", e)
        return "Planning unavailable. Proceed using the original task."


def is_tool_error(result: str) -> bool:
    """Check whether a tool returned an error message."""

    error_prefixes = (
        "error:",
        "search error:",
        "search failed:",
        "network error:",
        "calculation error:",
        "execution error:",
        "file reading error:"
    )

    return result.strip().lower().startswith(error_prefixes)


def run_agent(task: str, max_steps: int = MAX_STEPS) -> str:
    """Run the ReAct agent with planning, logging and error recovery."""

    if max_steps < 1:
        return "Error: max_steps must be at least 1."

    logger.info("=" * 50)
    logger.info("REACT AGENT STARTED")
    logger.info("USER TASK: %s", task)

    # Generate execution plan
    logger.info("GENERATING EXECUTION PLAN")

    plan = generate_plan(task)

    logger.info("EXECUTION PLAN:\n%s", plan)

    # Initialize conversation history
    contents = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=task)]
        )
    ]

    # Register Gemini tools
    gemini_tools = create_gemini_tools()

    config = types.GenerateContentConfig(
        system_instruction=(
            SYSTEM_INSTRUCTION
            + "\n\nExecution plan:\n"
            + plan
            + "\n\nFollow this plan where appropriate, "
              "but adapt if tool observations require changes."
        ),
        tools=gemini_tools,
        automatic_function_calling=types.AutomaticFunctionCallingConfig(
            disable=True
        )
    )

    # Track failures separately for each tool
    tool_failures = {}

    # ReAct execution loop
    for step in range(max_steps):

        logger.info("STEP %s/%s", step + 1, max_steps)

        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=contents,
                config=config
            )

        except Exception as e:
            logger.exception("Gemini API request failed")
            return f"Gemini API error: {str(e)}"

        # Validate Gemini response
        if not response.candidates:
            logger.error("Gemini returned no candidates")
            return "Error: Gemini returned no response candidates."

        model_content = response.candidates[0].content

        if model_content is None:
            logger.error("Gemini returned empty content")
            return "Error: Gemini returned empty content."

        # Add model response to conversation history
        contents.append(model_content)

        function_calls = response.function_calls

        # Execute requested tools
        if function_calls:

            function_responses = []

            for function_call in function_calls:

                tool_name = function_call.name
                arguments = dict(function_call.args or {})

                logger.info(
                    "DECISION: Execute tool '%s'",
                    tool_name
                )

                logger.info(
                    "ACTION: %s(%s)",
                    tool_name,
                    arguments
                )

                # Execute tool
                result = execute_tool(tool_name, arguments)

                logger.info("OBSERVATION: %s", result)

                # Detect tool failure
                if is_tool_error(result):

                    tool_failures[tool_name] = (
                        tool_failures.get(tool_name, 0) + 1
                    )

                    logger.warning(
                        "TOOL FAILURE: %s (Attempt %s/%s)",
                        tool_name,
                        tool_failures[tool_name],
                        MAX_TOOL_RETRIES + 1
                    )

                    if tool_failures[tool_name] > MAX_TOOL_RETRIES:

                        logger.error(
                            "Maximum tool retries exceeded for %s",
                            tool_name
                        )

                        return (
                            f"Tool '{tool_name}' failed after "
                            f"{MAX_TOOL_RETRIES} retries. "
                            "Unable to complete the task."
                        )

                else:
                    # Reset failure count after successful execution
                    tool_failures[tool_name] = 0

                # Always send the observation back to Gemini,
                # including errors, so it can decide what to do next.
                function_responses.append(
                    types.Part.from_function_response(
                        name=tool_name,
                        response={"result": result}
                    )
                )

            # Add all tool observations to conversation history
            contents.append(
                types.Content(
                    role="user",
                    parts=function_responses
                )
            )

            continue

        # Return final answer when no more tools are requested
        final_answer = response.text

        if final_answer:

            logger.info("FINAL ANSWER: %s", final_answer)
            logger.info("REACT AGENT FINISHED")
            logger.info("=" * 50)

            return final_answer

        logger.error("No tool call or final answer received")

        return (
            "Error: Gemini returned neither a tool call "
            "nor a final answer."
        )

    logger.warning("MAXIMUM EXECUTION STEPS REACHED")

    return "Max steps reached without completing the task."


if __name__ == "__main__":

    user_task = input("\nEnter your task: ")

    answer = run_agent(user_task)

    print("\nAgent result:", answer)
