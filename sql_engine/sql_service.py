from sqlalchemy import text
from database.database import engine


def execute_query(query):
    with engine.connect() as conn:
        result = conn.execute(text(query))
        return [dict(row._mapping) for row in result]
