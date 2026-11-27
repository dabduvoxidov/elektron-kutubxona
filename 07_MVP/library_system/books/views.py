from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Q
from django.db.models.deletion import ProtectedError
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from copies.models import Copy
from copies.services import RENTABLE
from members.permissions import LibrarianRequiredMixin
from .forms import BookForm
from .models import Book


class BookList(LoginRequiredMixin, ListView):
    """FR-07: qidiruv va filtr."""
    template_name = "books/list.html"
    paginate_by = 10

    def get_queryset(self):
        qs = Book.objects.all()
        q = self.request.GET.get("q", "").strip()
        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(author__icontains=q))
        holat = self.request.GET.get("holat", "")
        has_free = Book.objects.filter(copies__status__in=RENTABLE).values("pk")
        if holat == "mavjud":
            qs = qs.filter(pk__in=has_free)
        elif holat == "band":
            qs = qs.exclude(pk__in=has_free)
        return qs.annotate(avail=Count("copies", filter=Q(copies__status__in=RENTABLE))).order_by("title")


class BookDetail(LoginRequiredMixin, DetailView):
    model = Book
    template_name = "books/detail.html"


class BookCreate(LibrarianRequiredMixin, CreateView):
    model = Book
    form_class = BookForm
    template_name = "form.html"
    extra_context = {"title": "Yangi kitob", "back": reverse_lazy("book_list")}

    def get_success_url(self):
        messages.success(self.request, "Kitob qo'shildi")
        return reverse_lazy("book_detail", args=[self.object.pk])


class BookUpdate(LibrarianRequiredMixin, UpdateView):
    model = Book
    form_class = BookForm
    template_name = "form.html"
    extra_context = {"title": "Kitobni tahrirlash", "back": reverse_lazy("book_list")}

    def get_success_url(self):
        messages.success(self.request, "Kitob yangilandi")
        return reverse_lazy("book_detail", args=[self.object.pk])


class SafeDeleteView(LibrarianRequiredMixin, DeleteView):
    template_name = "confirm_delete.html"

    def form_valid(self, form):
        try:
            response = super().form_valid(form)
        except ProtectedError:
            messages.error(self.request, "Bog'liq ijara yozuvlari bor, o'chirib bo'lmaydi")
            return redirect(self.success_url)
        messages.success(self.request, "O'chirildi")
        return response


class BookDelete(SafeDeleteView):
    model = Book
    success_url = reverse_lazy("book_list")
