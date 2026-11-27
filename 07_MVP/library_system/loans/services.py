"""Ijaraga berish jarayonining yagona mas'ul servisi (02-bosqich, 03-bosqich 1-algoritm)."""
from datetime import date

from django.db import transaction

from copies import services as copies
from fines import services as fines
from members.models import Member
from .models import Loan


class LoanError(Exception):
    pass


class CopyUnavailableError(LoanError):
    pass


def rent_copy(copy_id, member_id, due_date, today=None):
    today = today or date.today()
    with transaction.atomic():
        if not copies.exists(copy_id):
            raise LoanError("Nusxa topilmadi")
        if not copies.is_available(copy_id):                 # FR-08
            raise CopyUnavailableError("Bu nusxa band")
        if not Member.objects.filter(pk=member_id).exists():
            raise LoanError("Kitobxon topilmadi")
        if due_date <= today:
            raise LoanError("Muddat noto'g'ri: kelajakdagi sana bo'lishi kerak")
        if not copies.mark_borrowed(copy_id):                # poyga holatidan himoya
            raise CopyUnavailableError("Bu nusxa band")
        return Loan.objects.create(copy_id=copy_id, member_id=member_id, borrowed_date=today, due_date=due_date)


def return_loan(loan_id, returned_date=None):
    returned_date = returned_date or date.today()
    with transaction.atomic():
        loan = Loan.objects.select_related("copy").get(pk=loan_id)
        if not loan.is_active:
            raise LoanError("Bu ijara allaqachon qaytarilgan")
        loan.returned_date = returned_date
        loan.save(update_fields=["returned_date"])
        copies.mark_returned(loan.copy_id)
        fines.create_fine_if_late(loan)
    return loan


def delete_loan(loan):
    with transaction.atomic():
        if loan.is_active:
            copies.mark_available(loan.copy_id)
        loan.delete()
