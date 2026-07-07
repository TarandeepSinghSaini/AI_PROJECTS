from src.utils.logger import log
def execute_sql(sql:str)->str:
    """
    Mock SQL execution.
    """

    log(f"Executing: {sql}")

    return "42 rows returned"