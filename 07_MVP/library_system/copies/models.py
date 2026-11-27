from django.db import models


class Copy(models.Model):
    STATUS = [("mavjud", "Mavjud"), ("band", "Band"), ("berildi", "Berildi"), ("qaytarildi", "Qaytarildi")]
    book = models.ForeignKey("books.Book", on_delete=models.CASCADE, related_name="copies")
    inventory_number = models.CharField("Inventar raqami", max_length=30, unique=True)
    status = models.CharField("Holati", max_length=20, choices=STATUS, default="mavjud")

    class Meta:
        ordering = ["inventory_number"]

    def __str__(self):
        return f"{self.inventory_number} ({self.get_status_display()})"
