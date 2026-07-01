import os
from openai import OpenAi
class LLMService:
    @classmethod
    def generate_sql():
        llm_model = os.getenv("LLM_MODEL_NAME")
        if llm_model == "OPENAI":
            
            return
        return 
