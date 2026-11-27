from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView

from books.views import SafeDeleteView
from .forms import MemberForm
from .models import Member
from .permissions import LibrarianRequiredMixin


class MemberList(LibrarianRequiredMixin, ListView):
    model = Member
    template_name = "members/list.html"
    paginate_by = 15


class MemberCreate(LibrarianRequiredMixin, CreateView):
    form_class = MemberForm
    model = Member
    template_name = "form.html"
    success_url = reverse_lazy("member_list")
    extra_context = {"title": "Yangi kitobxon", "back": reverse_lazy("member_list")}


class MemberUpdate(LibrarianRequiredMixin, UpdateView):
    form_class = MemberForm
    model = Member
    template_name = "form.html"
    success_url = reverse_lazy("member_list")
    extra_context = {"title": "Kitobxonni tahrirlash", "back": reverse_lazy("member_list")}


class MemberDelete(SafeDeleteView):
    model = Member
    success_url = reverse_lazy("member_list")
