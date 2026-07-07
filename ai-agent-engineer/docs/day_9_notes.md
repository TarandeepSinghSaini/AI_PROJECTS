Date: 06-07-2026 01:14 am

So far we have learned about:
1. Pydantic: which is a library that helps in creating classes that are capable of automatically validating the data, automatic type coercion and follows dependency injection pattern
2. We used fastapi library to create the api.
3. Created a post endpoint called generate_sql that takes a SqlRequest as an argument and Returns SqlResponse
4. SqlRequest and SqlResponse are pydantic models that automatically captures the FastApi request and response.
5. We added logging statement throughout the application to log request from user, llm model and base url used, tokens used
6. We then added .env file to contain the api keys and other configurations, loaded that using dotenv.load_dotenv() library method
7. We segregated the code in different file based on each ones reponsibilities
8. setting.py loads the .env and sets the variables like, api key, model name, base url, temperature, timeout.
9. api file contains the endpoint names thier controllers
10. llmservice.py contains the call to the prompt generator based on user question and tables schema, and then call to the llm provider. keeping the underlying llm provider selection flexible and modifiable
11. SqlRequest and SqlResponse moved to thier respective files
12. We requested the api and successfully received the response