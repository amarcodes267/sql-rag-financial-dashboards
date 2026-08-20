import re


def extract_financial_metrics(text):
    metrics = {}
    patterns = {
        "revenue": r"Revenue[:\s]+\$?([\d,\.]+)",
        "net_income": r"Net Income[:\s]+\$?([\d,\.]+)",
    }
    for key, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            metrics[key] = match.group(1)
    return metrics
