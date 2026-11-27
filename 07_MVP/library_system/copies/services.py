"""Nusxa holatiga kirishning yagona interfeysi (02-bosqich: past coupling)."""
from .models import Copy

RENTABLE = ("mavjud", "qaytarildi")


def exists(copy_id):
    return Copy.objects.filter(pk=copy_id).exists()


def is_available(copy_id):
    return Copy.objects.filter(pk=copy_id, status__in=RENTABLE).exists()


def mark_borrowed(copy_id):
    """Atomik: faqat berish mumkin bo'lgan nusxa 'berildi' ga o'tadi. Muvaffaqiyatni qaytaradi."""
    return Copy.objects.filter(pk=copy_id, status__in=RENTABLE).update(status="berildi") == 1


def mark_returned(copy_id):
    Copy.objects.filter(pk=copy_id).update(status="qaytarildi")


def mark_available(copy_id):
    Copy.objects.filter(pk=copy_id).update(status="mavjud")


def available_count(book_id):
    return Copy.objects.filter(book_id=book_id, status__in=RENTABLE).count()
