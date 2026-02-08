from datetime import datetime

def category_report(records):
    result = {}
    for r in records:
        result[r.category] = result.get(r.category, 0) + r.amount
    return result

def date_range_report(records, start, end):
    total = 0
    start = datetime.strptime(start, "%Y-%m-%d")
    end = datetime.strptime(end, "%Y-%m-%d")

    for r in records:
        d = datetime.strptime(r.date, "%Y-%m-%d")
        if start <= d <= end:
            total += r.amount
    return total
