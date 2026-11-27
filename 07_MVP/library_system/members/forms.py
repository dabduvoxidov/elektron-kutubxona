from django import forms
from django.contrib.auth.models import User
from .models import Member


class MemberForm(forms.ModelForm):
    username = forms.CharField(label="Login", max_length=150)
    password = forms.CharField(label="Parol", widget=forms.PasswordInput, min_length=6)

    class Meta:
        model = Member
        fields = ["full_name", "phone", "role"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:  # tahrirlashda login/parol o'zgarmaydi
            del self.fields["username"], self.fields["password"]

    def clean_username(self):
        u = self.cleaned_data["username"]
        if User.objects.filter(username=u).exists():
            raise forms.ValidationError("Bu login band")
        return u

    def save(self, commit=True):
        if not self.instance.pk:
            user = User.objects.create_user(self.cleaned_data["username"], password=self.cleaned_data["password"])
            self.instance.user = user
        return super().save(commit)
