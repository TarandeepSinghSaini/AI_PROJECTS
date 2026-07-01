from fastapi import FastAPI
from pydantic import BaseModel, Field
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)

class SQLRequest(BaseModel):
    question: str = Field(min_length=5)

class SQLResponse(BaseModel):
    generated_sql: str
    confidence: float
    timestamp: datetime

app = FastAPI(
    title = "Natural Language SQL API",
    version = "1.0"
)

@app.post("/generate-sql")
def generate_sql(request:SQLRequest) -> SQLResponse:
    if request:
        time = datetime.now()
        question = request.question.lower()
        logging.info("Request received:")
        logging.info(f'Question: {question}')
        if "customer" in question:
            sql = "SELECT * FROM customers;"
        elif "order" in question:
            sql = "SELECT * FROM orders;"
        else:
            sql = "SELECT 1;"
        logging.info(f'Generated SQL: {sql}')
        
        logging.info(f'Time: {time}')
        return SQLResponse(generated_sql=sql, confidence=0.95, timestamp=time)