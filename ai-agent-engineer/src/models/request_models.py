from pydantic import BaseModel, Field

class SqlRequest(BaseModel):
    question:str = Field(min_length=5)