from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Book(models.Model):
    title = models.CharField("Nomi", max_length=200)
    author = models.CharField("Muallif", max_length=150)
    isbn = models.CharField("ISBN", max_length=20, unique=True)
    year = models.PositiveIntegerField("Yil", validators=[MinValueValidator(1000), MaxValueValidator(2100)])

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return f"{self.title} ({self.author})"

    @property
    def available_count(self):
        from copies import services  # servis interfeysi orqali (past coupling)
        return services.available_count(self.pk)
