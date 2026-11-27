from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from books.models import Book
from copies.models import Copy
from fines.models import Fine
from loans.models import Loan
from loans.services import CopyUnavailableError, LoanError, rent_copy, return_loan
from members.models import Member

TODAY = date.today()
FUTURE = TODAY + timedelta(days=7)


def make_member(username, role="kitobxon"):
    u = User.objects.create_user(username, password="pass12345")
    return Member.objects.create(user=u, full_name=username.title(), role=role)


class Base(TestCase):
    def setUp(self):
        self.lib = make_member("lib", "kutubxonachi")
        self.reader = make_member("reader")
        self.book = Book.objects.create(title="Test kitob", author="A. Muallif", isbn="978-0000000001", year=2000)
        self.copy = Copy.objects.create(book=self.book, inventory_number="T-1")


class RentPositive(Base):  # 5 ta ijobiy
    def test_01_rent_available_copy(self):
        loan = rent_copy(self.copy.pk, self.reader.pk, FUTURE)
        self.copy.refresh_from_db()
        self.assertEqual(self.copy.status, "berildi")
        self.assertEqual(loan.member, self.reader)

    def test_02_rent_returned_copy_again(self):
        self.copy.status = "qaytarildi"; self.copy.save()
        rent_copy(self.copy.pk, self.reader.pk, FUTURE)
        self.assertEqual(Loan.objects.count(), 1)

    def test_03_return_sets_status(self):
        loan = rent_copy(self.copy.pk, self.reader.pk, FUTURE)
        return_loan(loan.pk)
        self.copy.refresh_from_db(); loan.refresh_from_db()
        self.assertEqual(self.copy.status, "qaytarildi")
        self.assertEqual(loan.returned_date, TODAY)

    def test_04_late_return_creates_fine(self):
        loan = rent_copy(self.copy.pk, self.reader.pk, TODAY + timedelta(days=1), today=TODAY - timedelta(days=10))
        return_loan(loan.pk, TODAY + timedelta(days=4))  # 3 kun kechikish
        fine = Fine.objects.get(loan=loan)
        self.assertEqual((fine.late_days, fine.amount), (3, Decimal("3000")))

    def test_05_reader_rents_for_self_via_web(self):
        self.client.login(username="reader", password="pass12345")
        self.client.post(reverse("rent_self", args=[self.copy.pk]))
        self.assertEqual(Loan.objects.get().member, self.reader)


class RentNegative(Base):  # 3 ta salbiy
    def test_06_borrowed_copy_rejected(self):
        rent_copy(self.copy.pk, self.reader.pk, FUTURE)
        with self.assertRaises(CopyUnavailableError):
            rent_copy(self.copy.pk, self.lib.pk, FUTURE)
        self.assertEqual(Loan.objects.count(), 1)

    def test_07_past_due_date_rejected(self):
        with self.assertRaises(LoanError):
            rent_copy(self.copy.pk, self.reader.pk, TODAY - timedelta(days=1))

    def test_08_unknown_copy_rejected(self):
        with self.assertRaises(LoanError):
            rent_copy(99999, self.reader.pk, FUTURE)


class BandBoundary(Base):  # "band nusxa qayta berilmasin": 3 ta chegaraviy
    def test_09_band_status_rejected(self):
        self.copy.status = "band"; self.copy.save()
        with self.assertRaises(CopyUnavailableError):
            rent_copy(self.copy.pk, self.reader.pk, FUTURE)
        self.copy.refresh_from_db()
        self.assertEqual((Loan.objects.count(), self.copy.status), (0, "band"))

    def test_10_due_date_today_rejected(self):
        with self.assertRaises(LoanError):
            rent_copy(self.copy.pk, self.reader.pk, TODAY)

    def test_11_return_on_due_date_no_fine_and_no_double_return(self):
        loan = rent_copy(self.copy.pk, self.reader.pk, TODAY + timedelta(days=1), today=TODAY - timedelta(days=5))
        return_loan(loan.pk, TODAY + timedelta(days=1))
        self.assertEqual(Fine.objects.count(), 0)
        with self.assertRaises(LoanError):
            return_loan(loan.pk)


class Permissions(Base):  # 2 ta ruxsat testi
    def test_12_reader_gets_403_on_librarian_pages(self):
        self.client.login(username="reader", password="pass12345")
        for name in ("dashboard", "loan_list", "loan_create", "member_list", "book_create"):
            self.assertEqual(self.client.get(reverse(name)).status_code, 403, name)

    def test_13_anonymous_redirected_to_login(self):
        r = self.client.get(reverse("book_list"))
        self.assertEqual(r.status_code, 302)
        self.assertIn("/login/", r.url)
