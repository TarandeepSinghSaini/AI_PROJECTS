# Day 4: Pydantic advanced and Structured output
## Session 1 
### Topic 1: Nested Models
Just like a DTO can be used inside another DTO, Pydantic BaseModel can also be used inside another BaseModel

`Practical`
Instead of having list of columns name we can create a separate model for columns with name and type. And then add this model in the List of columns of outer BaseModel which is TableSchema

```
class Column(BaseModel):
    column_name:str,
    data_type:str

class TableSchema(BaseModel):
    table_name:str,
    columns:list[Column]
```

### Topic 2: Optional Fields
Real database dont always have all the fields as required and hence we can mark some fields as Optional and set the default value if not provided.

`Practical`
Adding a new field example "nullable" and declaring its type as optional[bool] will help us keep this field which may or may not have values or set by user.
We have to keep a default value in our case for bool like True or False, so as to fallback in case user is not providing any value.

```
from typing import Optional

class Column(BaseModel):
    column_name:str
    data_type:str
    nullable:Optional[bool] = True

```
if we do not provide a default value and user keep the value empty then validation error occurs:
```
pydantic_core._pydantic_core.ValidationError: 1 validation error for Column
nullable
  Field required [type=missing, input_value={'column_name': 'id', 'data_type': 'int'}, input_type=dict]
```

## Session 2 
### Topic 1: Field validation
There are usecases where we need to set validation on the field like the size of the string must not be greater than 10 characters
In that case we use Field validations

```
From pydantic import BaseModel, Field
class Column(BaseModel):
    column_name:str = Field(max_length=15)
    data_type:str
    nullable:Optional[bool] = True
```

If user do not follow the above constraint, the following validation error occurs at runtime:
```
pydantic_core._pydantic_core.ValidationError: 1 validation error for TableSchema
table_name
  String should have at most 15 characters [type=string_too_long, input_value='customer123456789101112131415', input_type=str]
    For further information visit https://errors.pydantic.dev/2.13/v/string_too_long
``` 

### Topic 2: Generate JSON Schema
This helps in generating the Json version of an object. Helps alot while dealing with API's as JSON is a standard format for sending and recieving data between systems like Web applications, Ai agents, MCP servers, etc