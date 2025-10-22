from django.contrib import admin
from .models import (
    BookingStatus,
    Booking,
    ViewingSlot,
    ViewingStatus,
    ViewingAppointment,
    Favourite,
)


@admin.register(BookingStatus)
class BookingStatusAdmin(admin.ModelAdmin):
    list_display = ("status_id", "name")
    list_display_links = ("status_id", "name")
    search_fields = ("name",)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        "booking_id",
        "client",
        "property",
        "status",
        "start_date",
        "end_date",
        "created_at",
    )
    list_display_links = ("booking_id", "client", "property")
    list_filter = ("status", "start_date", "end_date", "created_at")
    search_fields = (
        "client__user__first_name",
        "client__user__last_name",
        "property__title",
        "property__address",
    )
    date_hierarchy = "created_at"
    autocomplete_fields = ("client", "property", "status")


@admin.register(ViewingSlot)
class ViewingSlotAdmin(admin.ModelAdmin):
    list_display = (
        "slot_id",
        "realtor",
        "property",
        "start_time",
        "end_time",
        "is_available",
        "is_booked",
        "created_at",
    )
    list_display_links = ("slot_id", "realtor", "property")
    list_filter = ("is_available", "is_booked", "start_time", "created_at")
    search_fields = (
        "realtor__user__first_name",
        "realtor__user__last_name",
        "property__title",
        "property__address",
    )
    list_editable = ("is_available", "is_booked")
    date_hierarchy = "start_time"
    autocomplete_fields = ("realtor", "property")


@admin.register(ViewingStatus)
class ViewingStatusAdmin(admin.ModelAdmin):
    list_display = ("status_id", "name")
    list_display_links = ("status_id", "name")
    search_fields = ("name",)


@admin.register(ViewingAppointment)
class ViewingAppointmentAdmin(admin.ModelAdmin):
    list_display = (
        "appointment_id",
        "client",
        "property",
        "viewing_slot",
        "status",
        "created_at",
    )
    list_display_links = ("appointment_id", "client", "property")
    list_filter = ("status", "created_at")
    search_fields = (
        "client__user__first_name",
        "client__user__last_name",
        "property__title",
        "property__address",
    )
    date_hierarchy = "created_at"
    autocomplete_fields = ("client", "property", "viewing_slot", "status")


@admin.register(Favourite)
class FavouriteAdmin(admin.ModelAdmin):
    list_display = ("favourite_id", "client", "property", "created_at")
    list_display_links = ("favourite_id", "client", "property")
    list_filter = ("created_at",)
    search_fields = (
        "client__user__first_name",
        "client__user__last_name",
        "property__title",
        "property__address",
    )
    date_hierarchy = "created_at"
    autocomplete_fields = ("client", "property")
