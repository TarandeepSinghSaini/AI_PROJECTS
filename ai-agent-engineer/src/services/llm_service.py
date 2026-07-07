import os
from openai import OpenAI
from src.config.settings import settings
from src.prompts import sql_prompts
import logging


logging.basicConfig(level=logging.INFO)

class LLMService:

    def __init__(self):
        self.client = OpenAI(
            api_key = settings.LLM_API_KEY,
            base_url = settings.LLM_BASE_URL
        )

    def generate_sql(self,question:str) -> str:
        logging.info(f'Generating sql for: {question}')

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
            logging.info(f'generated sql is: {generated_sql}')
        except Exception as ex:
            logging.exception(f'Unable to generate sql: {ex}')
            generated_sql = 'Unable to generate sql'
        return generated_sql
