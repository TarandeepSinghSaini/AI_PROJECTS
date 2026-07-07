1. Why should the FastAPI controller never know which LLM provider is being used?
Ans: First this removes the flexibility of changing underlying LLM models, also today there is only one endpoint tomorrow this will increase. keeping LLM provider at endpoint level will make doing modification difficult.

2. What responsibilities belong inside an LLMService
Ans: For now there is just one method that calls the LLM with SqlRequest to get the Sqlresponse and return this back to endpoint. this isolated the implementation of using the llm model and helps us keep the modification at one place when we want to change the model.

3. Why is logging token usage important?
Ans: it is important to understand the cost of usage and figure out if the performance of our prompts is impacting causing it. we can only improve when we know what is not working fine.

4. What kinds of failures should an AI application expect when calling an external LLM?
Ans: 1. Internal error, no response, limit exceeded, authorization error, rejection answer for certain prompts.

5. Suppose tomorrow your company wants to route:
SQL tasks → OpenAI
Code generation → Anthropic
Local inference → Ollama
How would your architecture support this?
Ans: we are maintaining a setting.py which will contain all the configuration, llmservice will resolve them based on the requirement. this llm service can be used as required


