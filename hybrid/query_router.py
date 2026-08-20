def route_query(query):
    sql_keywords = ["select", "from", "where", "sum", "count", "average", "total", "group by"]
    return "sql" if any(kw in query.lower() for kw in sql_keywords) else "rag"
