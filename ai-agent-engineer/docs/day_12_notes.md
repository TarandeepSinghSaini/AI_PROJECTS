date: 10 July 2026
Sprint 1 day 5

Topic: tool calling and function calling

Goal: Understand how an llm communicate its intention to use a tool and how my application executes a tool

Part 1 : Big misconception
Beginners think this happens: user -> LLM -> database

But it is immposible as LLM cannot:
* Open JDBC connection
* Execute sql
* Read local files
* Access Company's database
* Call python functions

Rather LLM only generates texual or structured data

How does tool calling actually works?
User -> Sqlagent -> LLMService -> LLM -> "I want tool X" -> SqlAgent executes tool -> SQL tool -> Database -> Result -> LLM Summarizes
Note: LLM never executes the tool agent does

Function calling is just structured intent
Instead of returning plain text:

``SELECT * FROM CUSTOMERS;``

the LLM returns:

```
{
    "tool":"execute_sql",
    "arguments":{
        "sql":"SELECT * FROM CUSTOMERS;"
    }
}
```

It is not sql anymore, its an instruction.
LLM says, I think you should call this tool

Notice something?
The llm instruction is in JSON format, but why?
Because this... ```Maybe execute execute_sql using select * from customers;``` cannot be parsed programatically.
JSON keeps it structured and standardized.

Now python can easily do...

```
tool_name = response.tool
sql_query = response.arguments.sql
```
This is where padantic matters.
we will create another response model as:

```
class ToolCall(BaseModel):
    tool: str
    arguments: dict
```

This is exactly mordern AI systems validate LLM output

What happens internally?

Step 1: User asks... show all customers

Step 2: Agent asks LLM... which tool should I use?

Step 3: 

```
{
    "tool":"execute_sql",
    "arguments":{
        "sql":"SELECT * FROM CUSTOMERS;"
    }
}
```

Step 4: python code runs
if tool="execute_sql":
    execute_sql(sql)

Step5: Database returns...

```
42 rows
```

Step 6: Agent sends back the output to LLM 

Step 7: LLM Response... There are 42 customer records in the database

This is powerful because tomorrow we may need to add different tools EmailTool, CalendarTool, etc. Agent do not need to change much. It simply receives a different tool request it to the correct implementation

Current architecture:
User -> FastAPI -> SQLAgent -> LLMService -> ToolCall Json -> SQLAgent -> SQLExecutor -> Database Result -> Final Response


Interview Questions

1. Why does an LLM return a tool request instead of executing the tool itself?
Ans: LLM is a text generator, it can only give structured instructions on the basis of input text. Execution must be triggered by the agent using the LLM as a brain to decide.
An LLM has no direct access to external systems. It cannot execute Python code, query databases, or call APIs. It generates a structured tool request, and the application is responsible for executing the requested tool securely.


2. Why is JSON a better format than plain text for tool calling?
Ans: JSON is structured and easy to parse programatically. LLM gives probabilistic outputs and may generate difference text everytime, but we can prompt llm to provide the output in a structured format like JSON to make it follow standardized format, which can be parsed by a programming language. Also library like Padantic makes it easier to deal with JSON parsing and validation.
when using structured output mode or tool calling, modern LLMs are constrained to produce a schema-compliant response. So JSON reduces variability and makes parsing reliable.

3. Why do we validate tool calls with Pydantic?
Ans: Pydantic is a library that is used to create requst and response models. these models can be easily converted in JSON format which is easy to parse and validate. on top of that we dont need to create custom validation as they can be automatic and easy to configure using Pydantic.
A tool call is generally a JSON object with instruction about tool name and arguments, as pydantic works well with JSON, we use it.
Think of the LLM as an external service, just like a third-party REST API.
You wouldn't blindly trust a payment gateway's response; similarly, you shouldn't blindly trust an LLM's output.
Pydantic acts as the gatekeeper:


4. If tomorrow you add an email_sender tool, which classes should change?
Ans: Adding an email tool would require:
New tool implementation (email_sender.py)
Agent routing logic (or a more generic ToolRegistry later)
Possibly prompt updates so the LLM knows the tool exists
The controller should not change.
The LLMService may only change if you're explicitly listing available tools there.
The idea is that new capabilities are added without affecting unrelated layers.

5. What is the role of the Agent during tool calling?
Ans: An agent is the middle layer or Orchestrator between LLM and actual tool. It receives user request and based on which it asks llm which tool to user, after the instructions from LLM it actually calls the tool and gives back the result to user.
An agent may perform multiple iterations before responding. We'll implement this when we study ReAct.