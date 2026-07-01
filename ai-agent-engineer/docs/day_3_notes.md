# Problem 1. Conda env was not activating
## Scenario : 
I was not being able to import BaseModel from pydantic and the code was failing.

## Issue : 
- The workspace was using base python venv (virtual environment) where pydantic was not installed, 
- We already installed pydantic in ai-agent venv.
- But the "conda activate ai-agent" was not activating the venv.

## Fix :
We used "conda init powershell" to initalized the conda environment on shell and restarted the shell
then env activation worked and python code also started working after activation of the ai-agent venv


# Problem 2. Using Pydantic BaseModel

## Scenario:
We used BaseModel as an argument of constructor and defined the type of the instance variables, instead of multiple parameters to initalize instance variable of the TableSchema class.

```
class TableSchema(BaseModel):
    table_name = str
    columns = list[str]

customer_table = TableSchema(
    table_name = "customer",
    columns = ["id", "name", "email"]
    )

print(customer_table)    
```

** OUTPUT **
```
table_name='customer' columns=['id', 'name', 'email']
```

## Learning:
BaseModel helps in implementing DTO design pattern, applying type validation, resolving types at runtime



# Problem 3. Pydantic BaseModel Validation
## Scenarios:
I changed the input of TableSchema object, by assigning the value to columns from list of column name to a single string literal

```
customer_table = TableSchema(
    table_name = "customer",
    columns = "wrong"
    )

print(customer_table)    
```

`OUTPUT`
```
pydantic_core._pydantic_core.ValidationError: 1 validation error for TableSchema
columns
  Input should be a valid list [type=list_type, input_value='wrong', input_type=str]
```
## Observation:
- It failed after we changed the input value of field who's type was defined in the constructor. 
- It does converted the values as List is not a String, instead it throws validation error.
- In our case the field *columns* was defined to store a list, so when we passed a string literal, it caused the validation error as seen in above output.

# Problem 4: Expanding Datamodel:
## Scenario
Added another field in the *TableSchema* datamodel to hold primary_key information.

## Observation:
- I added another field *primary_key* to hold string value.
- It worked fine

# Problem 4. Learnings
## How is Pydantic different from a normal Python class?

1. Normal class:  
    - Purpose : Custom behaviour and encapsulation
    - Validation : None (manual)
    - Coercion : None (manual)
    - Constructor : Manual
    - Serialization : Manual
    - Performance : Fast
    - Dependency : In-built library

2. Pydantic class:  
    - Purpose : Data Validation and Serialization
    - Validation : Enforced by default
    - Coercion : Automatic
    - Constructor : Auto-generated
    - Serialization : Built-in (model_dump_json())
    - Performance : Slow due to validation
    - Dependency : Third party library

## What similarities do you see between Pydantic and Java DTOs?

1. Serializablility
2. Maping database entities to api models