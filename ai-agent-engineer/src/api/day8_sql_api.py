from fastapi import FastAPI
from pydantic import BaseModel, Field
from datetime import datetime
from service import LLMFactory
import logging

logging.basicConfig(level=logging.INFO)

class SqlRequest(BaseModel):
    question:str = Field(min_length=5)

class SqlResponse(BaseModel):
    generated_sql:str
    confidence:float
    timestampt:datetime

app = FastAPI(
    title = "Natural Language SQL API",
    version = "2.0"
)

@app.post("generate_sql/")
def generate_sql(request:SqlRequest) -> SqlResponse:
    requested_question = request.question
    logging.info(f'Request received: question{requested_question}')
    sqlResponse = processRequest(requested_question)
    return sqlResponse

def processRequest(request:SqlRequest) -> SqlResponse:
    llm = LLMFactory.getModel()
    return llm.generateSQL(request);