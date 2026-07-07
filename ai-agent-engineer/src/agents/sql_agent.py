from src.tools.sql_executor import execute_sql
from src.utils.logger import log
class SQLAgent:
    def __init__(self):
        ...

    def answer(self, question: str):
        log(f'Generating sql for: {question}')
        sql = "select * from customers;"
        log(f'Generated sql: {sql}')
        return execute_sql(sql)
    