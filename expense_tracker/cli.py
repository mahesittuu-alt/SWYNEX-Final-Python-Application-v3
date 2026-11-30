import argparse
import logging
from pathlib import Path
from .exceptions import ExpenseTrackerError
from .services import ExpenseService
from .storage import ExpenseStorage

DEFAULT_FILE = Path("data") / "expenses.json"

def money(cents):
    return f"₹{cents / 100:,.2f}"

def build_parser():
    parser = argparse.ArgumentParser(description="SWYNEX Personal Expense Tracker")
    parser.add_argument("--data-file", default=str(DEFAULT_FILE), help="Custom JSON data file")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="Add an expense")
    add.add_argument("--title", required=True)
    add.add_argument("--amount", required=True)
    add.add_argument("--category", required=True)
    add.add_argument("--date", default="", help="Optional date: YYYY-MM-DD")
    commands.add_parser("list", help="List expenses")
    commands.add_parser("summary", help="Show spending summary")
    delete = commands.add_parser("delete", help="Delete an expense")
    delete.add_argument("--id", type=int, required=True)
    return parser

def main():
    logging.basicConfig(filename="expense_tracker.log", level=logging.ERROR,
                        format="%(asctime)s %(levelname)s %(message)s")
    args = build_parser().parse_args()
    service = ExpenseService(ExpenseStorage(args.data_file))
    try:
        if args.command == "add":
            item = service.add_expense(args.title, args.amount, args.category, args.date)
            print(f"Added expense #{item.expense_id}: {item.title} | {money(item.amount_cents)} | {item.category} | {item.expense_date}")
        elif args.command == "list":
            items = service.list_expenses()
            if not items:
                print("No expenses found. Add one using the 'add' command.")
            for item in items:
                print(f"#{item.expense_id} | {item.expense_date} | {item.title} | {item.category} | {money(item.amount_cents)}")
        elif args.command == "summary":
            print(f"Total expenses: {money(service.total())}")
            for category, cents in service.category_totals().items():
                print(f"{category}: {money(cents)}")
        elif args.command == "delete":
            service.delete_expense(args.id)
            print(f"Expense #{args.id} deleted.")
    except ExpenseTrackerError as exc:
        print(f"Error: {exc}")
        raise SystemExit(1)

if __name__ == "__main__":
    main()
