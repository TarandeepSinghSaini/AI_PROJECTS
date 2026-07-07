import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    def __init__(self):
        self.MODEL_NAME = os.getenv("LLM_MODEL_NAME")
        self.LLM_BASE_URL = os.getenv("LLM_BASE_URL")
        self.LLM_API_KEY = os.getenv("LLM_API_KEY")
        self.TEMPERATURE = float(os.getenv("TEMPERATURE"))
        self.TIMEOUT = os.getenv("TIMEOUT","120")
        
        self.SCHEMA = ""

        if not self.LLM_API_KEY:
            raise ValueError("LLM_API_KEY not configured!")

settings = Settings()
settings.SCHEMA = """
    customers(
        id INTEGER,
        name VARCHAR,
        email VARCHAR
    )

    orders(
        id INTEGER,
        customer_id INTEGER,
        amount DECIMAL
    )

    products(
        id INTEGER,
        name VARCHAR,
        price DECIMAL
    )
    """
print("Base URL:", settings.LLM_BASE_URL)
print("Model:", settings.MODEL_NAME)
print("Key Prefix:", settings.LLM_API_KEY[:8])