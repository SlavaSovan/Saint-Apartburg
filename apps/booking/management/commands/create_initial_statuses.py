from django.core.management.base import BaseCommand
from ...models import BookingStatus, ViewingStatus


class Command(BaseCommand):
    help = "Create initial booking and viewing statuses"

    def handle(self, *args, **options):
        booking_statuses = ["pending", "confirmed", "cancelled", "completed"]

        viewing_statuses = ["pending", "confirmed", "cancelled", "completed"]

        for status in booking_statuses:
            BookingStatus.objects.get_or_create(name=status)

        for status in viewing_statuses:
            ViewingStatus.objects.get_or_create(name=status)

        self.stdout.write(self.style.SUCCESS("Successfully created initial statuses"))
