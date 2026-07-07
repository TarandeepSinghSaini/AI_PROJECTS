from fastapi import FastAPI
from pydantic import BaseModel, Field
from datetime import datetime
from src.services.llm_service import LLMService
from src.models.response_models import SqlResponse
from src.models.request_models import SqlRequest
import logging

logging.basicConfig(level=logging.INFO)

app = FastAPI(
    title = "Natural Language SQL API",
    version = "2.0"
)

@app.post("/generate_sql")
def generate_sql(request:SqlRequest) -> SqlResponse:
    logging.info(f'Request received: question{request.question}')
    return processRequest(request.question)

def processRequest(question:str) -> SqlResponse:
    llmService = LLMService()
    sql = llmService.generate_sql(question)
    return SqlResponse(generated_sql=sql, confidence=0.95, time_stamp=datetime.now())