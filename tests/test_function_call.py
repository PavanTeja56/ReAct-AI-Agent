
from google.genai import types

from config.gemini_client import client, MODEL_NAME
from config.gemini_tools import create_gemini_tools


def test_function_call():

    tools = create_gemini_tools()

    prompt = """
    Find the current weather in Rajahmundry.
    Use the get_weather tool.
    """

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            tools=tools
        )
    )

    if response.function_calls:

        print("\nGemini selected a function!")

        for function_call in response.function_calls:

            print("Function name:", function_call.name)
            print("Arguments:", function_call.args)

    else:
        print("No function call returned.")
        print("Response:", response.text)


if __name__ == "__main__":
    test_function_call()
