Why does FastAPI perform better than many traditional Python frameworks?

ASGI:
FastApi is build on top of Asynchronous Server Gateway Interface ASGI specification to handle asynchronous high concurrency connections

Async support:
FastAPI supports asynchronous code natively because it is built on top of Starlette and complies with the ASGI (Asynchronous Server Gateway Interface) standard

Type hints:
In FastAPI, type hints are the core engine used to automatically validate request data, convert types, parse JSON request bodies, and generate interactive OpenAPI documentation.

Pydantic validation
FastAPI uses Pydantic as its core data validation and serialization library, allowing you to enforce data types, set field constraints, and structures via Python type hints


Why are Pydantic models preferred over plain dictionaries in AI applications?
We dont have to write custom validation in pydantic models, type coercion possible in pydantic, dependency injection pattern followed here.
 