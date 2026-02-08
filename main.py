from src.menu_ui import show_menu
from src.storage import load_records, save_records
from src.expense_record import ExpenseRecord
from src.validators import check_amount, check_date
from src.analytics import category_report, date_range_report
import shutil
from datetime import datetime

records = load_records()

while True:
    show_menu()
    choice = input("Enter choice: ")

    if choice == "1":
        amt = input("Amount: ")
        if not check_amount(amt):
            print("Invalid amount")
            continue

        cat = input("Category: ")
        date = input("Date (YYYY-MM-DD): ")
        if not check_date(date):
            print("Invalid date")
            continue

        note = input("Note: ")
        records.append(ExpenseRecord(amt, cat, date, note))
        save_records(records)
        print("Expense added")

    elif choice == "2":
        for r in records:
            print(r)

    elif choice == "3":
        report = category_report(records)
        for k, v in report.items():
            print(f"{k}: ₹{v}")

    elif choice == "4":
        s = input("Start date: ")
        e = input("End date: ")
        total = date_range_report(records, s, e)
        print("Total:", total)

    elif choice == "5":
        key = input("Search keyword: ").lower()
        for r in records:
            if key in r.category.lower() or key in r.note.lower():
                print(r)

    elif choice == "6":
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        shutil.copy(
            "daily-expense-tracker/data/expense_data.csv",
            f"daily-expense-tracker/data/backup_{ts}.csv"
        )
        print("Backup created")

    elif choice == "7":
        break
