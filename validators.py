from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from .exceptions import ValidationError

CATEGORIES = {"Food", "Travel", "Shopping", "Bills", "Health", "Education", "Other"}

def validate_title(value):
    if not isinstance(value, str) or not value.strip():
        raise ValidationError("Title cannot be empty.")
    if len(value.strip()) > 80:
        raise ValidationError("Title must be 80 characters or fewer.")
    return value.strip()

def validate_amount(value):
    try:
        amount = Decimal(str(value))
    except (InvalidOperation, ValueError):
        raise ValidationError("Enter a valid amount, for example 125.50.")
    if not amount.is_finite() or amount <= 0:
        raise ValidationError("Amount must be greater than zero.")
    if amount > Decimal("100000000"):
        raise ValidationError("Amount is too large.")
    return int((amount * 100).quantize(Decimal("1")))

def validate_category(value):
    category = str(value).strip().title()
    if category not in CATEGORIES:
        raise ValidationError("Choose: Food, Travel, Shopping, Bills, Health, Education, Other.")
    return category

def validate_date(value):
    if not value:
        return date.today().isoformat()
    try:
        return datetime.strptime(value, "%Y-%m-%d").date().isoformat()
    except ValueError:
        raise ValidationError("Date must use YYYY-MM-DD format.")
