
from google.genai import types

from tools.schemas import TOOL_SCHEMAS


def create_gemini_tools():
    """Convert our JSON schemas into Gemini function declarations."""

    function_declarations = []

    for schema in TOOL_SCHEMAS:

        function = types.FunctionDeclaration(
            name=schema["name"],
            description=schema["description"],
            parameters_json_schema=schema["parameters"]
        )

        function_declarations.append(function)

    gemini_tool = types.Tool(
        function_declarations=function_declarations
    )

    return [gemini_tool]


if __name__ == "__main__":

    tools = create_gemini_tools()

    print("Gemini tools created successfully!")

    for function in tools[0].function_declarations:
        print(f"Tool: {function.name}")

    print("Total tools:", len(tools[0].function_declarations))
