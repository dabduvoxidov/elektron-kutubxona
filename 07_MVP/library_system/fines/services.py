from decimal import Decimal
from .models import Fine

DAILY_RATE = Decimal("1000")  # so'm / kun


def create_fine_if_late(loan):
    late_days = (loan.returned_date - loan.due_date).days
    if late_days <= 0:
        return None
    fine, _ = Fine.objects.get_or_create(loan=loan, defaults={"late_days": late_days, "amount": DAILY_RATE * late_days})
    return fine
