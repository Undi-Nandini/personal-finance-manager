from datetime import datetime

def check_amount(value):
    try:
        return float(value) > 0
    except:
        return False

def check_date(value):
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return True
    except:
        return False
