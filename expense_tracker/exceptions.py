class ExpenseTrackerError(Exception):
    """Base application error."""

class ValidationError(ExpenseTrackerError):
    """Invalid user input."""

class StorageError(ExpenseTrackerError):
    """Data storage error."""

class ExpenseNotFoundError(ExpenseTrackerError):
    """Requested expense does not exist."""
