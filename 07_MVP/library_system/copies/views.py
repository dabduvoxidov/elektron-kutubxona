from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView

from books.models import Book
from books.views import SafeDeleteView
from members.permissions import LibrarianRequiredMixin
from .forms import CopyForm
from .models import Copy


class CopyCreate(LibrarianRequiredMixin, CreateView):
    """FR-02"""
    form_class = CopyForm
    template_name = "form.html"

    def dispatch(self, request, *a, **kw):
        self.book = get_object_or_404(Book, pk=kw["book_pk"])
        return super().dispatch(request, *a, **kw)

    def get_context_data(self, **kw):
        return super().get_context_data(title=f"Yangi nusxa: {self.book.title}", back=self.get_success_url(), **kw)

    def form_valid(self, form):
        form.instance.book = self.book
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("book_detail", args=[self.book.pk])


class CopyUpdate(LibrarianRequiredMixin, UpdateView):
    model = Copy
    form_class = CopyForm
    template_name = "form.html"

    def get_context_data(self, **kw):
        return super().get_context_data(title="Nusxani tahrirlash", back=self.get_success_url(), **kw)

    def get_success_url(self):
        return reverse_lazy("book_detail", args=[self.object.book_id])


class CopyDelete(SafeDeleteView):
    model = Copy

    def get_success_url(self):
        return reverse_lazy("book_detail", args=[self.object.book_id])
