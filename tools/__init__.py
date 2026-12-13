
from tools.weather import get_weather
from tools.web_search import search_web
from tools.python_executor import run_python_code
from tools.file_reader import read_file
from tools.calculator import calculate


TOOL_REGISTRY = {
    "get_weather": get_weather,
    "search_web": search_web,
    "run_python_code": run_python_code,
    "read_file": read_file,
    "calculate": calculate
}


# Required arguments and their expected types
TOOL_ARGUMENTS = {
    "get_weather": {
        "city": str
    },
    "search_web": {
        "query": str
    },
    "run_python_code": {
        "code": str
    },
    "read_file": {
        "filepath": str
    },
    "calculate": {
        "expression": str
    }
}


# Tools requiring user confirmation
SIDE_EFFECT_TOOLS = set()


def confirm_tool_execution(tool_name: str) -> bool:
    """Ask permission before executing side-effecting tools."""

    print("\n" + "=" * 50)
    print(f"CONFIRMATION REQUIRED: '{tool_name}'")
    print("This tool may perform an external or irreversible action.")

    choice = input("Do you want to continue? (yes/no): ").strip().lower()

    return choice in ("yes", "y")



def validate_arguments(tool_name: str, arguments: dict) -> str | None:
    """Validate required arguments and their types."""

    expected_arguments = TOOL_ARGUMENTS.get(tool_name)

    if expected_arguments is None:
        return "Error: Tool argument schema not found."

    missing = set(expected_arguments) - set(arguments)

    if missing:
        return (
            f"Error: Missing required arguments: "
            f"{', '.join(sorted(missing))}."
        )

    unexpected = set(arguments) - set(expected_arguments)

    if unexpected:
        return (
            f"Error: Unexpected arguments: "
            f"{', '.join(sorted(unexpected))}."
        )

    for argument_name, expected_type in expected_arguments.items():

        value = arguments[argument_name]

        if not isinstance(value, expected_type):
            return (
                f"Error: Argument '{argument_name}' "
                f"must be of type {expected_type.__name__}."
            )

        if not value.strip():
            return (
                f"Error: Argument '{argument_name}' "
                "cannot be empty."
            )

    return None


def execute_tool(tool_name: str, arguments: dict) -> str:
    """Validate, confirm and execute a registered tool."""

    tool = TOOL_REGISTRY.get(tool_name)

    if tool is None:
        return f"Error: Unknown tool '{tool_name}'."

    if not isinstance(arguments, dict):
        return "Error: Tool arguments must be a dictionary."

    # Validate before executing the function
    validation_error = validate_arguments(tool_name, arguments)

    if validation_error:
        return validation_error

    # Request confirmation if required
    if tool_name in SIDE_EFFECT_TOOLS:

        if not confirm_tool_execution(tool_name):
            return (
                f"Error: Execution of '{tool_name}' "
                "was cancelled by the user."
            )

    try:
        return str(tool(**arguments))

    except Exception as e:
        return f"Tool execution failed: {str(e)}"
