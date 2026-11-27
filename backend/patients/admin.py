from django.contrib import admin
from .models import Patient


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):

    list_display = (
        'rut',
        'first_name',
        'paternal_surname',
        'maternal_surname',
        'phone',
        'email',
        'is_active',
    )

    search_fields = (
        'rut',
        'first_name',
        'paternal_surname',
        'maternal_surname',
    )

    list_filter = ('is_active',)