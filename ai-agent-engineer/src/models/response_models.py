from pydantic import BaseModel
from datetime import datetime

class SqlResponse(BaseModel):
    generated_sql:str
    confidence:float
    time_stamp:datetime 

class SqlResultResponse(BaseModel):
    sql_result:str
    confidence:float
    time_stamp:datetime

class ToolArgument(BaseModel):
    sql:str

class ToolResponse(BaseModel):
    tool:str
    argument:ToolArgument