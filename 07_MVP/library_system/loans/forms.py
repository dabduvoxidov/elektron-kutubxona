from datetime import date, timedelta
from django import forms
from copies.models import Copy
from members.models import Member
from .models import Loan

DATE = lambda: forms.DateInput(format="%Y-%m-%d", attrs={"type": "date"})


class CopyChoice(forms.ModelChoiceField):
    def label_from_instance(self, c):
        return f"{c.book.title} | {c.inventory_number} ({c.get_status_display()})"


class LoanCreateForm(forms.Form):
    member = forms.ModelChoiceField(Member.objects.all(), label="Kitobxon")
    copy = CopyChoice(Copy.objects.select_related("book").order_by("book__title", "inventory_number"), label="Kitob nusxasi")
    due_date = forms.DateField(label="Qaytarish muddati", widget=DATE())

    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        self.fields["due_date"].initial = date.today() + timedelta(days=14)


class LoanUpdateForm(forms.ModelForm):
    class Meta:
        model = Loan
        fields = ["due_date"]
        widgets = {"due_date": DATE()}

    def clean_due_date(self):
        d = self.cleaned_data["due_date"]
        if d < self.instance.borrowed_date:
            raise forms.ValidationError("Muddat olingan sanadan oldin bo'lishi mumkin emas")
        return d
