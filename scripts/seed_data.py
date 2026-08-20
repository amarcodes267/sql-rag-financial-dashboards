from database.database import engine
from database.schema import init_db
from sqlalchemy import text


def seed():
    init_db()
    sample_data = [
        ("Acme Corp", "revenue", 1500000.0, "2024-01-01"),
        ("Acme Corp", "net_income", 250000.0, "2024-01-01"),
        ("Globex Inc", "revenue", 2200000.0, "2024-01-01"),
        ("Globex Inc", "net_income", 420000.0, "2024-01-01"),
        ("Initech", "revenue", 980000.0, "2024-01-01"),
        ("Initech", "net_income", 120000.0, "2024-01-01"),
    ]
    with engine.connect() as conn:
        for row in sample_data:
            conn.execute(
                text("INSERT INTO financial_data (company, metric, value, date) VALUES (:company, :metric, :value, :date)"),
                {"company": row[0], "metric": row[1], "value": row[2], "date": row[3]},
            )
        conn.commit()
    print("Seeded sample financial data.")


if __name__ == "__main__":
    seed()
