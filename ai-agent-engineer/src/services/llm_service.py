import os
from openai import OpenAI
from src.config.settings import settings
from src.prompts import sql_prompts
from src.utils.logger import log
from src.models.response_models import ToolResponse, ToolArgument


class LLMService:

    def __init__(self):
        self.client = OpenAI(
            api_key = settings.LLM_API_KEY,
            base_url = settings.LLM_BASE_URL
        )

    def generate_sql(self,question:str) -> str:
        log(f'Generating sql for: {question}')

        prompt = sql_prompts.build_text_to_sql_prompt(
            question=question,
            schema=settings.SCHEMA
        )

        try:
            response = self.client.chat.completions.create(
                model = settings.MODEL_NAME,
                messages = [
                    {
                        "role":"user",
                        "content":prompt
                    }
                ],
                temperature = settings.TEMPERATURE
            )
            
            generated_sql = response.choices[0].message.content.strip()
            log(f'generated sql is: {generated_sql}')
        except Exception as ex:
            log(f'Unable to generate sql: {ex}')
            generated_sql = 'Unable to generate sql'
        return generated_sql

    def get_tool_call(self,question:str)->ToolResponse:
        return ToolResponse(
            tool="execute_sql",
            argument=ToolArgument(
                sql="select * from customers;"
            )
        )