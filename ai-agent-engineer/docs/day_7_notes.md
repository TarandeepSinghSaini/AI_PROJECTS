Interview Question:
1. Why should Apikeys never be committed to github?
Answer: 
    1. It becomes visibile to everyone who can access the repository now or in future
    2. Everytime we change the key, it requires code changes 
    3. We cannot separate the configuration of different evironments
2. What problem do environment variables solve?
Answer:
    Environment variable solves all of the above problems that we face when we keep keys and password in source code.
3. Why is storing API keys in code dangerous?
Answer: 
    It leads to the leakage of system secrets for wider audience like testers, new developers, etc. which can lead to compromise of the system.

4. What advantages does the Responses API provide over a text-only API?
Asnwer: 
    Think of it as a more general "Ai Interation API", that can not just generate text in response, but can also generate image, do tool calling, give multimodal responses and even compatible for future model changes.

5. Why should token usage be logged in production systems?
Answer: 
    It helps in understanding the cost, performance and efficiency of the prompt, so we can improve the prompt to get better responses in lesser cost.

6. Suppose a model is extremely accurate but costs 10× more.
Answer:
    No, it depends on the usecase, not all require extreme accurancy. Like customer support require speed and cost efficienct instead of 100% accuracy.
7. Why do we validate LLM output with Pydantic instead of trusting it directly?
Answer: 
    Even though LLMs are getting advanced in reasoning and giving response, but eventually they are non deterministic. They can give incorrect or inconsistence response. Pydanctic helps in validating the those reponses and helps in handling in exceptional cases.

8. Architecture Challenge: 
We can design the architecture in such a way that, we dont have to change the Fastapi endpoint in case any llm model or service is unavailable.
We can create an interface which fast api will use to get response from. This interface will be the contract that gaurantees standard responses in case of success or failure. Separate Service layer will implement the actual logic of the interface. Service selection will be based on runtime requirements. We can use strategy design pattern for selection of LLM service. Also this creates a layer of abstraction between api and internal system.


What is LLM API?
The LLM API uses LLM capabilities to give AI powered respones to the exposed users.

Why use environment variable?
It help in isolating the keys or passwords from potential source code breaches. Also this isolation helps in maintaining different versions of this keys for different evironments.

Why are structured outputs important?
Structured outputs makes the responses deterministic, easy to parse, standardized.

Three things every production AI service should monitor.
Token usage, Model selection and security