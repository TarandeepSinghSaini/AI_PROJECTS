from src.utils.logger import log
from src.models.response_models import SqlResultResponse
from src.models.request_models import SqlRequest
from src.agents.sql_agent import SQLAgent
from fastapi import FastAPI
from datetime import datetime
app = FastAPI(
    title="Natural Language SQL API",
    version="4.0"
)

@app.post("/execute_sql")
def execute_sql(request:SqlRequest) -> SqlResultResponse:
    question = request.question
    log(f"User question received: {question}")
    sql_agent = SQLAgent()
    answer = sql_agent.answer(question)
    log(f"Returning final answer: {answer}")
    return SqlResultResponse(
        sql_result=answer,
        confidence="0.95",
        time_stamp=datetime.now()
    )