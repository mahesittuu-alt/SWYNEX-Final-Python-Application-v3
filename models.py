from dataclasses import dataclass

@dataclass(frozen=True)
class Expense:
    expense_id: int
    title: str
    amount_cents: int
    category: str
    expense_date: str

    def to_dict(self):
        return {
            "expense_id": self.expense_id,
            "title": self.title,
            "amount_cents": self.amount_cents,
            "category": self.category,
            "expense_date": self.expense_date,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(int(data["expense_id"]), str(data["title"]),
                   int(data["amount_cents"]), str(data["category"]),
                   str(data["expense_date"]))
