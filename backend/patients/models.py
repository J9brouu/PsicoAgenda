
from django.db import models
from .validators import validate_chilean_rut


class Patient(models.Model):

    rut = models.CharField(
        max_length=12,
        unique=True,
        validators=[validate_chilean_rut]
    )

    first_name = models.CharField(max_length=100)

    other_names = models.CharField(
        max_length=100,
        blank=True
    )

    paternal_surname = models.CharField(max_length=100)

    maternal_surname = models.CharField(max_length=100)

    email = models.EmailField(
        blank=True
    )

    phone = models.CharField(max_length=20)

    birth_date = models.DateField(
        null=True,
        blank=True
    )

    address = models.CharField(
        max_length=255,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    is_active = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        self.rut = self.rut.replace(".", "").upper()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.first_name} {self.paternal_surname} - {self.rut}"

    class Meta:
        verbose_name = "Paciente"
        verbose_name_plural = "Pacientes"
        ordering = ["paternal_surname", "first_name"]
