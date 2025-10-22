from django.contrib import admin
from .models import Client, Realtor


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ("email", "first_name", "last_name", "phone_number", "created_at")
    search_fields = ("email", "first_name", "last_name", "phone_number")
    readonly_fields = ("created_at",)
    fields = (
        "email",
        "first_name",
        "last_name",
        "phone_number",
        "image",
        "password",
        "created_at",
    )


@admin.register(Realtor)
class RealtorAdmin(admin.ModelAdmin):
    list_display = ("email", "first_name", "last_name", "phone_number", "created_at")
    search_fields = ("email", "first_name", "last_name", "phone_number")
    readonly_fields = ("created_at",)
    fields = (
        "email",
        "first_name",
        "last_name",
        "phone_number",
        "image",
        "password",
        "created_at",
    )
