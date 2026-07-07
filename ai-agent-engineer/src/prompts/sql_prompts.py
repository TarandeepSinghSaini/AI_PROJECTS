def build_text_to_sql_prompt(question: str, schema: str) -> str:
    return f"""
    You are an expert PostgreSQL assistant.

    Generate ONLY valid PostgreSQL SQL.

    Rules:
    - Return only SQL.
    - Do not explain.
    - Do not use markdown.
    - Use only tables from the schema.

    Database Schema:

    {schema}

    User Question:

    {question}
    """