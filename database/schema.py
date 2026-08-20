def init_db():
    from sqlalchemy import text
    from .database import engine
    with engine.connect() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS financial_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company TEXT,
                metric TEXT,
                value REAL,
                date TEXT
            )
        """))
        conn.commit()
