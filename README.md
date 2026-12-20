# Orion

**Specialised AI agents and goal-oriented system design**

Orion is an experimental AI agent harness written in Python, exploring the challenges of deploying specialised language model systems capable of reliably meeting defined operational objectives.

The initial implementation focuses on network and infrastructure diagnostics, providing language models with controlled access to real-world infrastructure information through a lightweight, custom-built agent harness.

## Research Motivation

General-purpose language models possess broad capabilities but do not necessarily exhibit the reliability required for specialised operational environments.

Orion investigates how system architecture, contextual information, tool availability and model selection influence an agent's ability to satisfy predefined goal specifications.

Key areas of investigation include:

- Specialised agent behaviour and instruction adherence.
- Progressive tool discovery and contextual loading.
- Structured tool invocation and execution.
- Model suitability for constrained operational tasks.
- Grounding model responses in external data.
- Reliability and failure modes in agentic systems.

## Architecture

Orion implements its own conversation management and tool execution mechanisms without relying on an external agent framework.

```mermaid
flowchart TD
    A[User Request] --> B[Orion Harness]
    B --> C[Language Model]
    C --> D{Tool Call Required?}
    D -->|Yes| E[Tool Dispatcher]
    E --> F[Skill Loading or Infrastructure Retrieval]
    F --> G[Tool Response]
    G --> B
    D -->|No| H[Assistant Response]
```

### Agent Harness

`main.py`

Manages conversation history, inference requests, tool definitions, tool dispatch and assistant responses.

The harness communicates with an OpenAI-compatible inference endpoint, allowing different compatible language models to be evaluated through the same implementation.

### Tool Execution

`tools.py`

Implements external capabilities available to the language model, including skill retrieval and infrastructure information retrieval through the Tailscale API.

### Behavioural Instructions

`AGENTS.md`

Defines the agent's operational context and behavioural instructions independently of the underlying implementation.

### Skill Definitions

`SKILLS.md`

Provides additional contextual information about available operational capabilities, loaded on demand.

## Progressive Tool Discovery

Rather than exposing every available capability immediately, Orion initially presents the language model with a limited tool set.

Additional capabilities are introduced through a tool-loading mechanism, allowing the agent to retrieve relevant operational context and access further functionality when required.

This design provides a foundation for investigating whether controlled capability exposure can improve specialised agent performance.

## Technology

| Technology | Purpose |
|---|---|
| Python | Agent harness and tool implementation |
| OpenAI-compatible API | Language model integration |
| JSON |
