import google.generativeai as genai
from utils.config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.0-flash")


def generate_sql_from_nl(query):
    prompt = (
        "You are a SQL assistant. Convert the following natural language query "
        "to a SQL query for a table named financial_data with columns: "
        "id, company, metric, value, date. Return ONLY the SQL query.\n\n"
        f"Query: {query}\n\nSQL:"
    )
    response = model.generate_content(prompt)
    return response.text.strip()
