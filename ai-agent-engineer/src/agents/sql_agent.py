from src.tools.sql_executor import execute_sql
from src.utils.logger import log
from src.services.llm_service import LLMService
from src.models.response_models import ToolResponse

class SQLAgent:
    def __init__(self):
        pass

    def answer(self, question: str):
        llmService = LLMService()
        log("Asking LLM for tool selection")
        tool_call:ToolResponse = llmService.get_tool_call(question)
        log(f"Tool selected: {tool_call.tool}")
        if "execute_sql" == tool_call.tool:
            return execute_sql(tool_call.argument.sql)
        return "No Response"
