# Conductor AI agents with harness toll calling in python

A lightweight, provider-agnostic runtime for experimenting with AI agents, tool calling, and LLM orchestration.

Conductor AI is an experimental Python project focused on building and orchestrating AI agents across different LLM providers.

The goal is to explore how different models behave when executing tasks, using tools, and following configurable execution policies — while measuring cost, latency, and reliability.

Rather than relying on a high-level agent framework, Conductor AI aims to provide a simple and extensible foundation for understanding and experimenting with agent runtimes.

## Project Goals

* Multi-Provider Support: Integrate different LLM providers through a consistent interface.

* Model Orchestration: Manage conversations and coordinate model interactions through a harness.

* Controlled Tool Calling: Define which tools an agent can access and which execution rules it must follow.

* Observability: Trace interactions between agents, models, and tools.

* Benchmarking: Compare model performance, latency, token usage, and execution costs.

## Current Features

* [ x ] OpenRouter integration.

* [ x ] Configurable LLM model.

* [ x ] Conversational harness.

* [ x ] Conversation history management.

* [ x ] Basic execution tracing.

* [ x ] Initial unit tests with a fake LLM client.

* [ x ] Provider abstraction and additional providers.

* [ x ] Tool calling and execution policies.

* [ x ] Execution limits and error handling.

* [ ] Model benchmarking and cost analysis.

## Architecture

```
conductor_ai/
├── src/
│   └── conductor_ai/
│       ├── __init__.py
│       ├── __main__.py
│       ├── ai_agent.py
│       ├── config.py
│       ├── harness.py
│       ├── llm.py
│       ├── provider/
│       │   └── openrouter.py
│       └── trace.py
├── tests/
├── pyproject.toml
└── uv.lock
```

## Requirements

* Python 3.10+
* uv
* an OpenRouter API key.

## Installation

Clone the repository:

``` git clone git@github.com:gallodev1994/conductor_ai.git ```

Navigate to the project directory:

``` cd conductor_ai ```

Install dependencies:

``` uv sync ```

Configure your OpenRouter API key using the environment variable expected by config.py.

For example, if your configuration uses OPENROUTER_API_KEY:

``` export OPENROUTER_API_KEY="your-api-key" ```

or create .env with this key value

## Running

Start the conversational agent:

``` uv run conductor_ai ```

You can interact with configured model directly through the terminal.

To exit the conversation:

``` you -> exit ```

## Running Tests

Run the unit thest suite:

``` uv run pytest -v ```

The tests use fake clients to validate agent behavior whithout requiring actual LLM API calls.

## Motivation

The project is also a learning and engineering experiment focused on undersdtanding the internal mechanisms behind AI agent systems.

The main objective is to explore how different LLMs can be orchestrated, evaluated, and controlled through lightweight extensible runtime.
