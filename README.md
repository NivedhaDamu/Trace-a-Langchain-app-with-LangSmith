# Week 2 | Day 3 – LangChain Tracing with LangSmith

## Overview

Built a simple LLM application using **LangChain and OpenAI**, integrated with **LangSmith** to monitor and trace model executions.

The application sends three different prompts to GPT-4o-mini and captures each execution automatically in LangSmith.

## Tech Stack

- Python 3.12
- LangChain
- OpenAI GPT-4o-mini
- LangSmith
- Visual Studio Code

## How It Works

```text
Three Different Prompts
         ↓
   LangChain App
         ↓
  OpenAI GPT-4o-mini
         ↓
   Generated Responses
         ↓
   Automatic Tracing
         ↓
   LangSmith Dashboard
```

## Implementation Highlights

- Integrated GPT-4o-mini using LangChain's `ChatOpenAI`.
- Executed three different prompts in a single Python application.
- Generated and displayed LLM responses.
- Enabled automatic tracing through environment variables.
- Configured the LangSmith project as `caie-week2`.
- Verified LangSmith API authentication.
- Monitored all three runs in the LangSmith dashboard.

## Observability with LangSmith

Successfully captured and inspected:

- Input prompts and generated outputs.
- Execution latency.
- Input and output token usage.
- Individual LLM execution traces.

## Key Learnings

- Integrating OpenAI models with LangChain.
- Understanding automatic LLM tracing.
- Configuring environment variables for LangSmith.
- Debugging API authentication issues.
- Monitoring LLM execution and token consumption.

## Outcome

Successfully built and traced a LangChain application with three LLM executions visible in the `caie-week2` LangSmith project.

