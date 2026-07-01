from pydantic import BaseModel
from datetime import datetime

class SqlResponse(BaseModel):
    generated_sql:str
    confidence:float
    time_stamp:datetime 