Interview Questions

Answer these after coding:

1. Why are structured JSON responses safer than plain text?
Ans: IT is deterministic. easy to parse, standardized throughout the application and between different applications, FastApi works well with struvtured Json response.

2. Why do AI applications commonly validate LLM outputs with Pydantic?
Ans: LLMs are probabilistic systems and cannot be trusted to always return the expected format. Pydantic ensures that the application only processes responses that satisfy the agreed contract.

3. What happens if the LLM returns malformed JSON?
Ans: There are two stages:
Json parsing: python fails before pydantic even sees it
Schema validation: json parses but the schema is not as per the model, hence pydantic raises the exception

4. Who should be responsible for validating the response?
FastAPI
LLMService
Controller
Database layer
Explain.

Ans: LLMService is responsible for validating LLM responses because it owns communication with the external AI service.

5. If tomorrow the response becomes

{
  "generated_sql":"",
  "confidence":0.92,
  "tables":["customers"]
}
Which files need to change?
Think in terms of separation of concerns.

Ans: 
Response model
Prompt
Possibly service parsing
Controller unchanged
This is exactly why we separate responsibilities.