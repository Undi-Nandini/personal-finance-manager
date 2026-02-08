import csv
import os
from src.expense_record import ExpenseRecord

FILE_PATH = "daily-expense-tracker/data/expense_data.csv"

def load_records():
    records = []
    if not os.path.exists(FILE_PATH):
        return records

    with open(FILE_PATH, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            records.append(
                ExpenseRecord(row['Amount'], row['Category'], row['Date'], row['Note'])
            )
    return records

def save_records(records):
    with open(FILE_PATH, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Date', 'Category', 'Amount', 'Note'])
        for r in records:
            writer.writerow(r.to_row())
