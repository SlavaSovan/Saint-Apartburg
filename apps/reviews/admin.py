from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = (
        "review_id",
        "client",
        "rating",
        "title",
        "is_approved",
        "created_at",
    )
    list_display_links = (
        "review_id",
        "client",
        "rating",
        "title",
    )
    list_filter = ("rating", "is_approved", "created_at")
    search_fields = (
        "client__user__first_name",
        "client__user__last_name",
        "title",
        "content",
    )
    list_editable = ("is_approved",)
    date_hierarchy = "created_at"
