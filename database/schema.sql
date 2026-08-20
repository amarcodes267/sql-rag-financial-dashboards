CREATE TABLE IF NOT EXISTS financial_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company TEXT,
    metric TEXT,
    value REAL,
    date TEXT
);
