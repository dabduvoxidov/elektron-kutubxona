from datetime import date, timedelta

from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import FormView, ListView, UpdateView

from books.views import SafeDeleteView
from members.permissions import LibrarianRequiredMixin
from .forms import LoanCreateForm, LoanUpdateForm
from .models import Loan
from .services import LoanError, delete_loan, rent_copy, return_loan


class LoanList(LibrarianRequiredMixin, ListView):
    template_name = "loans/list.html"
    paginate_by = 15

    def get_queryset(self):
        qs = Loan.objects.select_related("copy__book", "member")
        h = self.request.GET.get("holat", "")
        if h == "faol":
            qs = qs.filter(returned_date__isnull=True)
        elif h == "muddati":
            qs = qs.filter(returned_date__isnull=True, due_date__lt=date.today())
        elif h == "qaytarilgan":
            qs = qs.filter(returned_date__isnull=False)
        return qs


class LoanCreate(LibrarianRequiredMixin, FormView):
    """FR-04: ijara yaratish (kitob nusxasini ijaraga berish)."""
    form_class = LoanCreateForm
    template_name = "form.html"
    success_url = reverse_lazy("loan_list")
    extra_context = {"title": "Yangi ijara", "back": reverse_lazy("loan_list")}

    def get_initial(self):
        init = super().get_initial()
        if self.request.GET.get("copy"):
            init["copy"] = self.request.GET["copy"]
        return init

    def form_valid(self, form):
        d = form.cleaned_data
        try:
            rent_copy(d["copy"].pk, d["member"].pk, d["due_date"])
        except LoanError as e:
            form.add_error(None, str(e))
            return self.form_invalid(form)
        messages.success(self.request, "Ijara rasmiylashtirildi")
        return super().form_valid(form)


class LoanUpdate(LibrarianRequiredMixin, UpdateView):
    model = Loan
    form_class = LoanUpdateForm
    template_name = "form.html"
    success_url = reverse_lazy("loan_list")
    extra_context = {"title": "Ijarani tahrirlash", "back": reverse_lazy("loan_list")}


class LoanDelete(SafeDeleteView):
    model = Loan
    success_url = reverse_lazy("loan_list")

    def form_valid(self, form):
        delete_loan(self.get_object())
        messages.success(self.request, "Ijara o'chirildi")
        return redirect(self.success_url)


class LoanReturn(LibrarianRequiredMixin, View):
    def post(self, request, pk):
        try:
            return_loan(pk)
            messages.success(request, "Nusxa qaytarildi")
        except LoanError as e:
            messages.error(request, str(e))
        return redirect("loan_list")


class RentSelf(LoginRequiredMixin, View):
    """UC-02: kitobxon nusxani o'zi ijaraga oladi (14 kunga)."""
    def post(self, request, copy_id):
        member = getattr(request.user, "member", None)
        if member is None:
            raise PermissionDenied
        try:
            rent_copy(copy_id, member.pk, date.today() + timedelta(days=14))
            messages.success(request, "Kitob ijaraga olindi (14 kun)")
        except LoanError as e:
            messages.error(request, str(e))
        return redirect("cabinet")
