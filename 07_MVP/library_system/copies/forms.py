from django import forms
from .models import Copy


class CopyForm(forms.ModelForm):
    class Meta:
        model = Copy
        fields = ["inventory_number", "status"]
