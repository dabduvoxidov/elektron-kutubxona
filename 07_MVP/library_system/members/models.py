from django.contrib.auth.models import User
from django.core.validators import RegexValidator
from django.db import models


class Member(models.Model):
    ROLES = [("kutubxonachi", "Kutubxonachi"), ("kitobxon", "Kitobxon")]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="member")
    full_name = models.CharField("F.I.Sh.", max_length=150)
    phone = models.CharField("Telefon", max_length=20, blank=True,
                             validators=[RegexValidator(r"^\+?[0-9 \-]{7,20}$", "Telefon raqami noto'g'ri")])
    role = models.CharField("Rol", max_length=20, choices=ROLES, default="kitobxon")
    registered = models.DateField("Ro'yxatdan o'tgan sana", auto_now_add=True)

    class Meta:
        ordering = ["full_name"]

    def __str__(self):
        return self.full_name

    def delete(self, *args, **kwargs):
        user = self.user
        result = super().delete(*args, **kwargs)  # bog'liq ijara bo'lsa ProtectedError
        user.delete()
        return result
