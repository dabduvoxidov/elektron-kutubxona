"""Sintetik demo ma'lumotni qayta tiklash (NFR-05): python manage.py seed_data [--books N]"""
from datetime import date, timedelta

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from books.models import Book
from copies.models import Copy
from fines.models import Fine
from loans.models import Loan
from loans.services import rent_copy, return_loan
from members.models import Member

AUTHORS = ["A. Karimov", "B. Rahimova", "S. Yusupov", "D. Aliyeva", "M. Tursunov", "N. Ergasheva"]


class Command(BaseCommand):
    help = "Demo ma'lumotni tozalab, qaytadan yaratadi"

    def add_arguments(self, parser):
        parser.add_argument("--books", type=int, default=12)

    def handle(self, *a, **o):
        for m in (Fine, Loan, Copy, Book, Member):
            m.objects.all().delete()
        User.objects.filter(is_superuser=False).delete()
        n = o["books"]
        Book.objects.bulk_create([Book(title=f"Namuna kitob {i}", author=AUTHORS[i % len(AUTHORS)],
                                       isbn=f"978-{i:09d}", year=1990 + i % 35) for i in range(1, n + 1)])
        books = list(Book.objects.all())
        Copy.objects.bulk_create([Copy(book=b, inventory_number=f"INV-{b.pk:05d}-{k}") for b in books for k in (1, 2)])

        def mk(username, name, role, phone):
            u = User.objects.create_user(username, password=f"{username}123")
            return Member.objects.create(user=u, full_name=name, role=role, phone=phone)

        mk("kutubxona", "Demo Kutubxonachi", "kutubxonachi", "+998 90 000 00 01")
        readers = [mk(f"kitobxon{i}", f"Demo Kitobxon {i}", "kitobxon", f"+998 90 000 00 0{i + 1}") for i in (1, 2, 3)]
        copies = list(Copy.objects.all()[:6])
        today = date.today()
        if len(copies) >= 6:
            rent_copy(copies[0].pk, readers[0].pk, today + timedelta(days=10))
            rent_copy(copies[1].pk, readers[1].pk, today + timedelta(days=5))
            late = rent_copy(copies[2].pk, readers[2].pk, today + timedelta(days=3), today=today - timedelta(days=20))
            Loan.objects.filter(pk=late.pk).update(due_date=today - timedelta(days=6))  # muddati o'tgan faol ijara
            old = rent_copy(copies[3].pk, readers[0].pk, today - timedelta(days=5), today=today - timedelta(days=30))
            return_loan(old.pk, today)  # kechikib qaytarilgan -> jarima
            copies[4].status = "band"
            copies[4].save()
        self.stdout.write(self.style.SUCCESS(
            "Tayyor. Kutubxonachi: kutubxona / kutubxona123; kitobxon: kitobxon1 / kitobxon1123"))
