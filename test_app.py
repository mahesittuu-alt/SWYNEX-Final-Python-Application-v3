import tempfile
import unittest
from pathlib import Path
from expense_tracker.exceptions import ExpenseNotFoundError, ValidationError
from expense_tracker.services import ExpenseService
from expense_tracker.storage import ExpenseStorage

class ExpenseTrackerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.service = ExpenseService(ExpenseStorage(Path(self.temp.name) / "expenses.json"))

    def tearDown(self):
        self.temp.cleanup()

    def test_add_and_list(self):
        self.service.add_expense("Lunch", "120.50", "Food", "2026-11-30")
        self.assertEqual(len(self.service.list_expenses()), 1)

    def test_category_total(self):
        self.service.add_expense("Lunch", "100", "Food")
        self.service.add_expense("Dinner", "50", "Food")
        self.assertEqual(self.service.category_totals()["Food"], 15000)

    def test_delete(self):
        self.service.add_expense("Bus", "30", "Travel")
        self.service.delete_expense(1)
        self.assertEqual(self.service.list_expenses(), [])

    def test_invalid_amount(self):
        with self.assertRaises(ValidationError):
            self.service.add_expense("Lunch", "-2", "Food")

    def test_missing_id(self):
        with self.assertRaises(ExpenseNotFoundError):
            self.service.delete_expense(999)

if __name__ == "__main__":
    unittest.main()
