import json
import logging
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from .exceptions import StorageError
from .models import Expense

logger = logging.getLogger(__name__)

class ExpenseStorage:
    def __init__(self, file_path):
        self.file_path = Path(file_path)

    def load(self):
        if not self.file_path.exists():
            return []
        try:
            with self.file_path.open("r", encoding="utf-8") as stream:
                data = json.load(stream)
            if not isinstance(data, list):
                raise ValueError("JSON root must be a list.")
            return [Expense.from_dict(row) for row in data]
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
            logger.exception("Could not load expense data")
            raise StorageError(f"Could not read expense data: {exc}") from exc

    def save(self, expenses):
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        temp_name = None
        try:
            with NamedTemporaryFile("w", encoding="utf-8", dir=self.file_path.parent,
                                   delete=False, suffix=".tmp") as stream:
                temp_name = stream.name
                json.dump([item.to_dict() for item in expenses], stream, indent=4)
                stream.write("\n")
            os.replace(temp_name, self.file_path)
        except OSError as exc:
            if temp_name and os.path.exists(temp_name):
                os.unlink(temp_name)
            logger.exception("Could not save expense data")
            raise StorageError(f"Could not save expense data: {exc}") from exc
