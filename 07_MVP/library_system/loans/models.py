from datetime import date
from django.db import models


class Loan(models.Model):
    copy = models.ForeignKey("copies.Copy", on_delete=models.PROTECT, related_name="loans")
    member = models.ForeignKey("members.Member", on_delete=models.PROTECT, related_name="loans")
    borrowed_date = models.DateField("Olingan sana", default=date.today)
    due_date = models.DateField("Qaytarish muddati")
    returned_date = models.DateField("Qaytarilgan sana", null=True, blank=True)

    class Meta:
        ordering = ["-borrowed_date", "-id"]

    def __str__(self):
        return f"Ijara #{self.pk}"

    @property
    def is_active(self):
        return self.returned_date is None

    @property
    def is_overdue(self):
        return self.is_active and self.due_date < date.today()

    @property
    def state(self):
        if not self.is_active:
            return "qaytarildi"
        return "muddati o'tgan" if self.is_overdue else "berildi"
