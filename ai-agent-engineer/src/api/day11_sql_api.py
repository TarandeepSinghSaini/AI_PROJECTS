from fastapi import FastAPI
from src.models.request_models import SqlRequest
from src.models.response_models import SqlResultResponse
from src.agents.sql_agent import SQLAgent
from datetime import datetime
from src.utils.logger import log
app = FastAPI(
    title="Natural Language SQL API",
    version="3.0"
)

@app.post("/execute_sql")
def execute_sql(request:SqlRequest)->SqlResultResponse:
    log(f'Recieved request from user: {request}')
    ques = request.question
    log('Calling SQLAgent...')
    sql_agent = SQLAgent()

    try:
        answer = sql_agent.answer(ques)
    except Exception as e:
        log("api failed!")
        return SqlResultResponse(
        sql_result = "Internal error", 
        confidence = 0,
        time_stamp = datetime.now()
        ) 
    
    log('Response recieved sucssesfully')
    return SqlResultResponse(
        sql_result = answer, 
        confidence = 0.95,
        time_stamp = datetime.now()
        )
