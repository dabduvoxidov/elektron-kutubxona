from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect, render

from copies.models import Copy
from copies.services import RENTABLE
from books.models import Book
from fines.models import Fine
from loans import reports
from loans.models import Loan
from members.permissions import LibrarianRequiredMixin, is_librarian
from django.views.generic import TemplateView


@login_required
def home(request):
    return redirect("dashboard" if is_librarian(request.user) else "cabinet")


class Dashboard(LibrarianRequiredMixin, TemplateView):
    template_name = "dashboard.html"

    def get_context_data(self, **kw):
        ctx = super().get_context_data(**kw)
        ctx.update(
            n_books=Book.objects.count(),
            n_available=Copy.objects.filter(status__in=RENTABLE).count(),
            n_active=Loan.objects.filter(returned_date__isnull=True).count(),
            n_fines=Fine.objects.filter(paid=False).count(),
            overdue=reports.overdue_loans(),
            no_copies=reports.books_without_available(),
        )
        return ctx


@login_required
def cabinet(request):
    member = getattr(request.user, "member", None)
    if member is None:
        raise PermissionDenied
    loans = member.loans.select_related("copy__book")
    fines = Fine.objects.filter(loan__member=member).select_related("loan__copy__book")
    return render(request, "cabinet.html", {"member": member, "loans": loans, "fines": fines})
