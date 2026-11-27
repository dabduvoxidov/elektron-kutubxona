from django.db import models


class Fine(models.Model):
    loan = models.OneToOneField("loans.Loan", on_delete=models.CASCADE, related_name="fine")
    late_days = models.PositiveIntegerField("Kechikkan kun")
    amount = models.DecimalField("Summa (so'm)", max_digits=10, decimal_places=2)
    paid = models.BooleanField("To'langan", default=False)

    class Meta:
        ordering = ["paid", "-id"]

    def __str__(self):
        return f"Jarima #{self.pk}"
