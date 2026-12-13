# ReAct AI Agent – Tool-Based Reasoning with Gemini

## 1. Project Overview

This project implements an AI agent using the **ReAct (Reasoning and Acting) pattern**.

The agent uses Google's Gemini API to understand user requests, generate execution plans, select appropriate tools, execute them, observe their results, and provide final responses.

The agent supports multi-step problem-solving through tool calling and maintains conversation history throughout execution.

## 2. Features

- ReAct-based agent execution loop.
- Gemini-powered tool selection and function calling.
- Five functional tools.
- JSON-schema-based tool declarations.
- Multi-tool and sequential tool execution.
- Execution planning before task execution.
- Structured execution logging.
- Tool error detection and recovery.
- Maximum execution-step configuration.
- Tool argument validation.
- Human-in-the-loop confirmation mechanism for future side-effecting tools.

## 3. Technologies Used

- Python
- Google Gemini API
- Google GenAI SDK
- OpenWeatherMap API
- SerpAPI
- Requests
- Python AST
- Python-dotenv

## 4. Available Tools

| Tool | Functionality |
|---|---|
| `get_weather` | Retrieves current weather information for a city. |
| `search_web` | Searches the web using SerpAPI. |
| `run_python_code` | Evaluates restricted numerical Python expressions. |
| `read_file` | Reads supported files from the project's data directory. |
| `calculate` | Evaluates mathematical expressions safely. |

## 5. Project Structure

```text
ReAct-ai-agent/
│
├── agent/
│   ├── __init__.py
│   └── agent.py
│
├── config/
│   ├── __init__.py
│   ├── gemini_client.py
│   ├── gemini_tools.py
│   └── logger.py
│
├── tools/
│   ├── __init__.py
│   ├── weather.py
│   ├── web_search.py
│   ├── python_executor.py
│   ├── file_reader.py
│   ├── calculator.py
│   └── schemas.py
│
├── data/
│   └── sample.txt
│
├── tests/
│   ├── test_tools.py
│   ├── test_function_call.py
│   ├── test_agent.py
│   ├── test_sequential_tools.py
│   ├── test_error_handling.py
│   ├── test_max_steps.py
│   ├── test_planning.py
│   ├── test_error_recovery.py
│   ├── test_input_validation.py
│   └── test_full_integration.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## 6. Installation and Setup

### Step 1: Clone the repository

```bash
git clone <your-github-repository-url>
cd ReAct-ai-agent
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure API keys

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_gemini_api_key
SERPAPI_API_KEY=your_serpapi_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
```

Replace the placeholders with your actual API keys.

**Never commit your `.env` file to GitHub.**

## 7. Running the Agent

Run the following command from the project root:

```bash
python -m agent.agent
```

Enter a task when prompted:

```text
Enter your task: Get the weather in Hyderabad.
```

The agent generates an execution plan, selects the appropriate tool, executes it, and returns the result.


## Docker Deployment

### Build Docker Image

```bash
docker build -t react-ai-agent .
```

### Run Docker Container

```bash
docker run -it --rm --env-file .env react-ai-agent
```

### Environment Variables

The application requires:

- GEMINI_API_KEY
- SERPAPI_API_KEY
- OPENWEATHER_API_KEY

The `.env` file is passed at runtime and excluded from the Docker image.

### Container Configuration

- Base image: Python 3.11 Slim
- Working directory: /app
- Runtime: Python CLI
- Execution: `python -m agent.agent`
- User: Non-root application user


## 8. Example Multi-Tool Task

**User request:**

```text
Get the current weather in Hyderabad
and convert the temperature into Fahrenheit.
```

**Execution flow:**

1. Gemini generates an execution plan.
2. The agent calls `get_weather`.
3. The weather tool returns the temperature in Celsius.
4. The agent observes the result.
5. Gemini selects the `calculate` tool.
6. The calculator converts Celsius into Fahrenheit.
7. The agent generates the final response.

**Conversion formula:**

```text
Fahrenheit = (Celsius × 9/5) + 32
```

## 9. ReAct Execution Trace

The agent logs its execution process:

- User task
- Generated execution plan
- Step number
- Tool selection decision
- Tool execution action
- Tool observation
- Final answer

These logs provide a trace of the agent's tool-based decision and execution process.

## 10. Error Handling and Validation

The project includes:

- Unknown-tool detection.
- Missing argument detection.
- Unexpected argument detection.
- Argument type validation.
- Empty argument validation.
- Tool execution error handling.
- Tool retry tracking.
- Maximum execution-step enforcement.
- Graceful termination when execution cannot continue.

## 11. Testing

Run individual tests:

```bash
python -m tests.test_tools
python -m tests.test_function_call
python -m tests.test_agent
python -m tests.test_sequential_tools
python -m tests.test_error_handling
python -m tests.test_max_steps
python -m tests.test_planning
python -m tests.test_error_recovery
python -m tests.test_input_validation
python -m tests.test_full_integration
```

## 12. Future Improvements

- Add more external API integrations.
- Support additional tools.
- Implement persistent conversation memory.
- Add more advanced planning strategies.
- Introduce human approval for external actions.
- Improve tool recovery and monitoring.

## 13. Conclusion

This project demonstrates how an AI agent can use the ReAct pattern to solve tasks through reasoning-driven tool selection, execution, observation, and iterative problem-solving.

It combines LLM-based decision-making with practical Python tools to perform multi-step tasks.
