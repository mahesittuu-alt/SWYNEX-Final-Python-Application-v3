from .exceptions import ExpenseNotFoundError
from .models import Expense
from .validators import validate_amount, validate_category, validate_date, validate_title

class ExpenseService:
    def __init__(self, storage):
        self.storage = storage

    def list_expenses(self):
        return sorted(self.storage.load(), key=lambda item: (item.expense_date, item.expense_id), reverse=True)

    def add_expense(self, title, amount, category, expense_date=""):
        expenses = self.storage.load()
        new_id = max((item.expense_id for item in expenses), default=0) + 1
        expense = Expense(new_id, validate_title(title), validate_amount(amount),
                          validate_category(category), validate_date(expense_date))
        expenses.append(expense)
        self.storage.save(expenses)
        return expense

    def delete_expense(self, expense_id):
        expenses = self.storage.load()
        remaining = [item for item in expenses if item.expense_id != expense_id]
        if len(remaining) == len(expenses):
            raise ExpenseNotFoundError(f"No expense found with ID {expense_id}.")
        self.storage.save(remaining)

    def category_totals(self):
        totals = {}
        for item in self.storage.load():
            totals[item.category] = totals.get(item.category, 0) + item.amount_cents
        return dict(sorted(totals.items()))

    def total(self):
        return sum(item.amount_cents for item in self.storage.load())
