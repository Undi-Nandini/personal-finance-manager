class ExpenseRecord:
    def __init__(self, amount, category, date, note):
        self.amount = float(amount)
        self.category = category
        self.date = date
        self.note = note

    def to_row(self):
        return [self.date, self.category, self.amount, self.note]

    def __str__(self):
        return f"{self.date} | {self.category} | ₹{self.amount} | {self.note}"
