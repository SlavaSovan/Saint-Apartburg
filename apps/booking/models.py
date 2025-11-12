from django.db import models
from apps.main.models import Property
from apps.users.models import Client, Realtor


class BookingStatus(models.Model):
    status_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, verbose_name="Название статуса", unique=True)

    class Meta:
        db_table: str = "booking_status"
        verbose_name = "Статус бронирования"
        verbose_name_plural = "Статусы бронирований"

    def __str__(self):
        return self.name


class Booking(models.Model):
    booking_id = models.AutoField(primary_key=True)
    client = models.ForeignKey(
        Client,
        on_delete=models.CASCADE,
        verbose_name="Клиент",
    )
    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        verbose_name="Объект",
    )
    status = models.ForeignKey(
        BookingStatus,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name="Статус",
    )
    start_date = models.DateTimeField(verbose_name="Дата начала брони")
    end_date = models.DateTimeField(verbose_name="Дата окончания брони")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        db_table: str = "booking"
        verbose_name = "Бронирование"
        verbose_name_plural = "Бронирования"

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        old_status = None

        if not is_new:
            try:
                old_booking = Booking.objects.get(pk=self.pk)
                old_status = old_booking.status.name if old_booking.status else None
            except Booking.DoesNotExist:
                pass

        super().save(*args, **kwargs)

        new_status = self.status.name if self.status else None
        if old_status != new_status:
            self.update_property_status()

    def update_property_status(self):
        from apps.main.models import (
            PropertyStatus,
        )  # Импорт нужен здесь, чтобы избежать циркулярный импорт

        if self.status and self.property:
            booked_status, created = PropertyStatus.objects.get_or_create(
                status="booked", defaults={"status": "booked"}
            )

            available_status, created = PropertyStatus.objects.get_or_create(
                status="active", defaults={"status": "active"}
            )

            if self.status.name == "confirmed":
                self.property.status = booked_status
                self.property.save()
            else:
                self.property.status = available_status
                self.property.save()

    def __str__(self):
        return f"Бронь #{self.booking_id} - {self.property.title}"


class ViewingSlot(models.Model):
    slot_id = models.AutoField(primary_key=True)
    realtor = models.ForeignKey(
        Realtor, on_delete=models.CASCADE, verbose_name="Риелтор"
    )
    property = models.ForeignKey(
        Property, on_delete=models.CASCADE, verbose_name="Объект"
    )
    start_time = models.DateTimeField(verbose_name="Начало слота")
    end_time = models.DateTimeField(verbose_name="Конец слота")
    is_available = models.BooleanField(default=True, verbose_name="Доступен")
    is_booked = models.BooleanField(default=False, verbose_name="Забронирован")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        db_table: str = "viewing_slot"
        verbose_name = "Слот для просмотра"
        verbose_name_plural = "Слоты для просмотра"
        ordering = ["start_time"]

    def __str__(self):
        return (
            f"Слот {self.start_time.strftime('%d.%m.%Y %H:%M')} - {self.property.title}"
        )

    def can_book(self):
        return self.is_available and not self.is_booked


class ViewingStatus(models.Model):
    status_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, verbose_name="Название статуса", unique=True)

    class Meta:
        db_table: str = "viewing_status"
        verbose_name = "Статус просмотра"
        verbose_name_plural = "Статусы просмотров"

    def __str__(self):
        return self.name


class ViewingAppointment(models.Model):
    appointment_id = models.AutoField(primary_key=True)
    client = models.ForeignKey(Client, on_delete=models.CASCADE, verbose_name="Клиент")
    property = models.ForeignKey(
        Property, on_delete=models.CASCADE, verbose_name="Объект"
    )
    viewing_slot = models.ForeignKey(
        ViewingSlot, on_delete=models.CASCADE, verbose_name="Слот просмотра"
    )
    status = models.ForeignKey(
        ViewingStatus, on_delete=models.SET_NULL, null=True, verbose_name="Статус"
    )
    comments = models.TextField(blank=True, null=True, verbose_name="Комментарии")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        db_table: str = "viewing_appointment"
        verbose_name = "Запись на просмотр"
        verbose_name_plural = "Записи на просмотр"

    def __str__(self):
        return f"Просмотр #{self.appointment_id} - {self.property.title}"

    def save(self, *args, **kwargs):
        if not self.pk:
            self.viewing_slot.is_booked = True
            self.viewing_slot.save()
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        self.viewing_slot.is_booked = False
        self.viewing_slot.save()
        super().delete(*args, **kwargs)


class Favourite(models.Model):
    favourite_id = models.AutoField(primary_key=True)
    client = models.ForeignKey(
        Client,
        on_delete=models.CASCADE,
        verbose_name="Клиент",
    )
    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        verbose_name="Объект",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        db_table: str = "favorite"
        verbose_name = "Избранное"
        verbose_name_plural = "Избранные"
        unique_together = ["client", "property"]

    def __str__(self):
        return f"Избранное: {self.client} - {self.property.title}"
