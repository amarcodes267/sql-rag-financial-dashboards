from google import genai

from utils.config import GEMINI_API_KEY


client = genai.Client(api_key=GEMINI_API_KEY)


def generate_sql_from_nl(query):
    prompt = f"""
You are a SQL expert working with a financial database.

Convert the user's question into a SQLite SQL query.

User question:
{query}

Rules:
- Return ONLY the SQL query.
- Do not use markdown.
- Do not explain the query.
- Use SQLite syntax.
- Use only tables and columns that exist in the database.

SQL:
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    return response.text.strip()