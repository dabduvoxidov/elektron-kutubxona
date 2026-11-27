from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect
from django.views import View
from django.views.generic import ListView

from members.permissions import LibrarianRequiredMixin
from .models import Fine


class FineList(LibrarianRequiredMixin, ListView):
    """FR-05"""
    model = Fine
    template_name = "fines/list.html"
    paginate_by = 15

    def get_queryset(self):
        return Fine.objects.select_related("loan__member", "loan__copy__book")


class FinePay(LibrarianRequiredMixin, View):
    def post(self, request, pk):
        fine = get_object_or_404(Fine, pk=pk)
        fine.paid = not fine.paid
        fine.save(update_fields=["paid"])
        messages.success(request, "Jarima holati yangilandi")
        return redirect("fine_list")
