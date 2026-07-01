Question:

1. Where does the Large Language Model actually execute?

A) Inside your FastAPI application

B) On OpenAI/Anthropic servers (unless using a local model)

C) Inside the browser
Answer : B

2. Which prompt has a higher probability of generating correct SQL?

A) Prompt A
Generate SQL

B)Prompt B
You are an expert PostgreSQL assistant.

Database:

customers(id,name,email)

Generate only valid PostgreSQL SQL.

Question:
Show all customers.

Why?

Answer: Prompt B, as we are giving more context on how the LLM should respond by using Rolebased prompt and also adding contraint.



3. Suppose:
Input: 500 tokens
Output: 300 tokens
How many total tokens are billed?

Answer: It depends on the model or company owning the model, also cost of input token and output token may vary.

4. Should you use:
temperature = 0
or
temperature = 1
Why? and Which is safer for production?

Answer: It depends on the requirements, if we want model to give precise output then lower temperature is kept other wise creative and out of the box output require high temperature.

5. If an agent needs information beyond the context window, what should it do?
A) Crash
B) Retrieve only relevant information dynamically (RAG)
C) Increase temperature

Answer: B

6. Which output is easier to validate?
A)I think the answer is SELECT ...
B){ "generated_sql":"SELECT * FROM customers;" }
Why?

Answer: B, because it is a standard way across systems and easier to parse programatically.

7. Which optimization usually reduces cost?
A) Sending the entire database schema every request
B) Sending only the relevant schema using retrieval

Answer: B


Interview Round
1. What is the difference between an LLM and an LLM API?
Answer: An LLM is the Large Language model that breaks down text into tokens and predicts next token based on the underlying machine learning model, while LLM API is API that uses the intelligence of an LLM model.

2. Why are Pydantic models valuable when consuming LLM responses?
Answer: We can model request and response based on LLM's input and output requirements

3. Why are AI agents built around JSON contracts instead of plain text?
Answer: JSON is structured and less verbose hence consumes less tokens per request, also doesnt fills up context windows quickly.

4. What is the purpose of temperature?
Answer: temperature helps in defining the deviation in the response from the fact given by a LLM model. on scale of 0 to 1, higher the number higher the deviation.

5. If you had to build a banking AI assistant, would you choose:
temperature = 0
or
temperature = 0.9
Explain your reasoning.
Answer: We need to keep temperature=0 as we need to get precise fact from the LLM. As customer would want to get exact balance amount instead of some hallucinated response. However, temperature can be higher when we want LLM to suggest investment plan when the risk appetite of the customer is higher. 


Bonus System Design Question

Imagine our current architecture:
User -> FastAPI -> Dummy SQL Generator -> Response

Tomorrow we will replace only one component:
User -> FastAPI -> OpenAI Responses API -> Structured JSON -> Pydantic -> Response
Question: Why is this a good software design? Which SOLID principle or backend design principle does this demonstrate?

Answer: We respecting Single resposibility and open-closed principle here, which makes it a smart software design as future enchancements can easility be done without modifying current code.
