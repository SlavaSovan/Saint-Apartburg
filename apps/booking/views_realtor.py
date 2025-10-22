from datetime import datetime, timedelta
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from apps.main.models import Property
from apps.users.decorators import realtor_required
from .models import (
    Booking,
    ViewingAppointment,
    ViewingSlot,
    BookingStatus,
    ViewingStatus,
)
from .forms import (
    BulkViewingSlotForm,
    RealtorPropertyForm,
    BookingStatusForm,
    ViewingSlotForm,
    ViewingStatusForm,
)


@login_required
@realtor_required
def realtor_dashboard(request):
    """Дашборд риелтора"""
    realtor = request.user

    # Статистика
    stats = {
        "total_properties": Property.objects.filter(realtor=realtor).count(),
        "active_properties": Property.objects.filter(
            realtor=realtor, status__status="active"
        ).count(),
        "total_bookings": Booking.objects.filter(property__realtor=realtor).count(),
        "pending_bookings": Booking.objects.filter(
            property__realtor=realtor, status__name="pending"
        ).count(),
        "total_viewings": ViewingAppointment.objects.filter(
            property__realtor=realtor
        ).count(),
        "pending_viewings": ViewingAppointment.objects.filter(
            property__realtor=realtor, status__name="pending"
        ).count(),
        "total_slots": ViewingSlot.objects.filter(realtor=realtor).count(),
        "available_slots": ViewingSlot.objects.filter(
            realtor=realtor, is_available=True, is_booked=False
        ).count(),
    }

    # Последние активности
    recent_bookings = (
        Booking.objects.filter(property__realtor=realtor)
        .select_related("client", "property", "status")
        .order_by("-created_at")[:5]
    )

    recent_viewings = (
        ViewingAppointment.objects.filter(property__realtor=realtor)
        .select_related("client", "property", "viewing_slot", "status")
        .order_by("-created_at")[:5]
    )

    context = {
        "stats": stats,
        "recent_bookings": recent_bookings,
        "recent_viewings": recent_viewings,
    }

    return render(request, "bookings/realtor/dashboard.html", context)


@login_required
@realtor_required
def realtor_properties(request):
    """Список объектов риелтора"""
    properties = (
        Property.objects.filter(realtor=request.user)
        .select_related("district", "building_type", "layout_type", "status")
        .annotate(
            bookings_count=Count("booking", distinct=True),
            viewings_count=Count("viewingappointment", distinct=True),
        )
        .order_by("-created_at")
    )

    return render(
        request, "bookings/realtor/properties.html", {"properties": properties}
    )


@login_required
@realtor_required
def realtor_property_create(request):
    """Создание нового объекта"""
    if request.method == "POST":
        form = RealtorPropertyForm(request.POST, request.FILES)
        if form.is_valid():
            property_obj = form.save(commit=False)
            property_obj.realtor = request.user
            property_obj.status_id = 1  # active status
            property_obj.save()
            messages.success(request, "Объект успешно создан!")
            return redirect("bookings:realtor_properties")
    else:
        form = RealtorPropertyForm()

    return render(
        request,
        "bookings/realtor/create_property.html",
        {"form": form, "title": "Создание объекта"},
    )


@login_required
@realtor_required
def realtor_property_edit(request, property_id):
    """Редактирование объекта"""
    property_obj = get_object_or_404(
        Property, property_id=property_id, realtor=request.user
    )

    if request.method == "POST":
        form = RealtorPropertyForm(request.POST, request.FILES, instance=property_obj)
        if form.is_valid():
            form.save()
            messages.success(request, "Объект успешно обновлен!")
            return redirect("bookings:realtor_properties")
    else:
        form = RealtorPropertyForm(instance=property_obj)

    return render(
        request,
        "bookings/realtor/edit_property.html",
        {"form": form, "title": "Редактирование объекта", "property": property_obj},
    )


@login_required
@realtor_required
def realtor_bookings(request):
    """Бронирования объектов риелтора"""
    bookings = (
        Booking.objects.filter(property__realtor=request.user)
        .select_related("client", "property", "status")
        .order_by("-created_at")
    )

    status_filter = request.GET.get("status")
    if status_filter:
        bookings = bookings.filter(status__name=status_filter)

    statuses = BookingStatus.objects.all()

    return render(
        request,
        "bookings/realtor/bookings.html",
        {"bookings": bookings, "statuses": statuses},
    )


@login_required
@realtor_required
def realtor_booking_update(request, booking_id):
    """Изменение статуса бронирования"""
    booking = get_object_or_404(
        Booking, booking_id=booking_id, property__realtor=request.user
    )

    if request.method == "POST":
        form = BookingStatusForm(request.POST, instance=booking)
        if form.is_valid():
            form.save()
            messages.success(request, "Статус бронирования обновлен!")
            return redirect("bookings:realtor_bookings")
    else:
        form = BookingStatusForm(instance=booking)

    return render(
        request,
        "bookings/realtor/booking_update.html",
        {"form": form, "booking": booking},
    )


@login_required
@realtor_required
def realtor_viewings(request):
    """Записи на просмотр объектов риелтора"""
    viewings = (
        ViewingAppointment.objects.filter(property__realtor=request.user)
        .select_related("client", "property", "viewing_slot", "status")
        .order_by("-created_at")
    )

    # Фильтрация по статусу
    status_filter = request.GET.get("status")
    if status_filter:
        viewings = viewings.filter(status__name=status_filter)

    statuses = ViewingStatus.objects.all()

    return render(
        request,
        "bookings/realtor/viewings.html",
        {"viewings": viewings, "statuses": statuses},
    )


@login_required
@realtor_required
def realtor_viewing_update(request, viewing_id):
    """Изменение статуса записи на просмотр"""
    viewing = get_object_or_404(
        ViewingAppointment, appointment_id=viewing_id, property__realtor=request.user
    )

    if request.method == "POST":
        form = ViewingStatusForm(request.POST, instance=viewing)
        if form.is_valid():
            form.save()
            messages.success(request, "Статус записи на просмотр обновлен!")
            return redirect("bookings:realtor_viewings")
    else:
        form = ViewingStatusForm(instance=viewing)

    return render(
        request,
        "bookings/realtor/viewings_update.html",
        {"form": form, "viewing": viewing},
    )


@login_required
@realtor_required
def realtor_slots(request):
    """Слоты для просмотров риелтора"""
    slots = (
        ViewingSlot.objects.filter(realtor=request.user)
        .select_related("property")
        .order_by("-start_time")
    )

    return render(request, "bookings/realtor/slots.html", {"slots": slots})


@login_required
@realtor_required
def create_viewing_slot(request):
    """Создание одиночного слота"""
    if request.method == "POST":
        form = ViewingSlotForm(request.POST)
        if form.is_valid():
            slot = form.save(commit=False)
            slot.realtor = request.user
            slot.save()
            messages.success(request, "Слот для просмотра успешно создан!")
            return redirect("bookings:realtor_slots")
    else:
        form = ViewingSlotForm()
        # Ограничиваем выбор объектов только теми, которые принадлежат риелтору
        form.fields["property"].queryset = Property.objects.filter(realtor=request.user)

    return render(request, "bookings/realtor/create_slot.html", {"form": form})


@login_required
@realtor_required
def create_bulk_slots(request):
    """Массовое создание слотов"""
    if request.method == "POST":
        form = BulkViewingSlotForm(request.POST)
        if form.is_valid():
            property_obj = form.cleaned_data["property"]
            start_date = form.cleaned_data["start_date"]
            end_date = form.cleaned_data["end_date"]
            time_slots = form.cleaned_data["time_slots"]

            created_count = 0
            current_date = start_date

            while current_date <= end_date:
                for time_slot in time_slots:
                    start_time = datetime.combine(
                        current_date, datetime.strptime(time_slot, "%H:%M").time()
                    )
                    end_time = start_time + timedelta(hours=1)

                    # Создаем слот если его еще нет
                    if not ViewingSlot.objects.filter(
                        property=property_obj, start_time=start_time
                    ).exists():
                        ViewingSlot.objects.create(
                            realtor=request.user,
                            property=property_obj,
                            start_time=start_time,
                            end_time=end_time,
                        )
                        created_count += 1

                current_date += timedelta(days=1)

            messages.success(request, f"Создано {created_count} слотов!")
            return redirect("bookings:realtor_slots")
    else:
        form = BulkViewingSlotForm()
        # Ограничиваем выбор объектов только теми, которые принадлежат риелтору
        form.fields["property"].queryset = Property.objects.filter(realtor=request.user)

    return render(request, "bookings/realtor/create_bulk_slots.html", {"form": form})


@login_required
@realtor_required
def toggle_slot_availability(request, slot_id):
    """Включение/выключение доступности слота"""
    slot = get_object_or_404(ViewingSlot, slot_id=slot_id, realtor=request.user)
    slot.is_available = not slot.is_available
    slot.save()

    status = "доступен" if slot.is_available else "недоступен"
    messages.success(request, f"Слот теперь {status}")
    return redirect("bookings:realtor_slots")
