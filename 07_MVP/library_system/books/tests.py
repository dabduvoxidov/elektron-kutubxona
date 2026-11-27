from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from books.models import Book
from copies.models import Copy
from members.models import Member


class BookCrud(TestCase):  # 4 ta integratsion test (Kitob CRUD)
    def setUp(self):
        u = User.objects.create_user("lib", password="pass12345")
        Member.objects.create(user=u, full_name="Lib", role="kutubxonachi")
        self.client.login(username="lib", password="pass12345")
        self.data = {"title": "Yangi", "author": "Muallif", "isbn": "978-1111111111", "year": 2010}

    def test_14_create(self):
        r = self.client.post(reverse("book_create"), self.data)
        self.assertEqual(r.status_code, 302)
        self.assertTrue(Book.objects.filter(isbn="978-1111111111").exists())

    def test_15_read_and_search(self):
        Book.objects.create(**self.data)
        Book.objects.create(title="Boshqa", author="Boshqa", isbn="978-2222222222", year=2001)
        r = self.client.get(reverse("book_list"), {"q": "yangi"})
        self.assertEqual([b.title for b in r.context["object_list"]], ["Yangi"])

    def test_16_update(self):
        b = Book.objects.create(**self.data)
        self.client.post(reverse("book_update", args=[b.pk]), {**self.data, "title": "O'zgargan"})
        b.refresh_from_db()
        self.assertEqual(b.title, "O'zgargan")

    def test_17_delete(self):
        b = Book.objects.create(**self.data)
        Copy.objects.create(book=b, inventory_number="X-1")
        self.client.post(reverse("book_delete", args=[b.pk]))
        self.assertFalse(Book.objects.filter(pk=b.pk).exists())
