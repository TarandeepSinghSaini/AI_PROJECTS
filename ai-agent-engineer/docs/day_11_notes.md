Sprint 1 Day 4:

Intro:
Until now we have built an service that takes a question and asks an llm to generate sql
An AI agent does more than generate text - it reasons, decides and uses tools

Topic : Tool calling and the agent loop(The conceptual foundation)

Objective
- To understand why just llm is not an Ai agent
- To create first version of Agent looks (using mocked tools and not real function calling yet)

What we have build so far:
user -> Fastapi -> llm service -> llm -> sql

What we are building
User -> Agent -> Reason -> Should I use a tool? -> yes -> tool calling -> result -> llm -> Final answer

Goal:
- Understanding what is an AI agent
- What is tool?
- Differentiating between  prompting and tool usage
- Agent loop (Reason -> act -> observe)
- Why tools are essential for reliable AI system


1. Why isn't an LLM by itself considered an AI Agent?
Ans. Because LLM can only generate output for a given prompt, but an AI agent takes the input, does the reasoning, decides to call a tool and repeats until the desired outcome is generated

2. What is a tool in agentic ai?
Ans. A tool is a method of function that the agent can use to access the resources, gain information or refine the output
It could also represent: REST API, Database, MCP Server, Browser, Calculator, Local executable

3. Explain the reason -> act -> observe in own words?
Ans. It is the way an agent is designed to work as it takes the input from a user or another agent then do reasoning, after that decides to use tools which is the act and then observes the output to either do previous steps or not in order to refine the result before return it to the receiver.

4. why shouldn't an LLM directly guess the database answers?
Ans. LLM is probabilistic, its responses may or may not be useful if we purely depend on its output. That why we require tools to connect to the database, documents or facts.

5. Where should Sql execution happen?
Ans. Sql tool should be responsible for execution of the sql as FastAPI is responsible for parsing and send request and responses, LLMService is responsible for calling the LLM provider and utilizing the LLMs as brain of the api, SQLAgent orchestrates one or more tools. It doesn't own them.