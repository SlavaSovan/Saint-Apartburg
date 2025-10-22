from datetime import timedelta
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from apps.main.models import Property
from apps.users.decorators import client_required
from .models import (
    Booking,
    BookingStatus,
    ViewingAppointment,
    ViewingSlot,
    ViewingStatus,
    Favourite,
)
from .forms import (
    BookingForm,
    BulkViewingSlotForm,
    ViewingAppointmentForm,
    ViewingSlotForm,
)


@login_required
@client_required
def create_booking(request, property_id):
    property_obj = get_object_or_404(Property, property_id=property_id)

    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.client = request.user
            booking.property = property_obj
            booking.status = BookingStatus.objects.get(name="pending")
            booking.save()
            messages.success(request, "Бронирование создано успешно!")
            return redirect("main:property_detail", property_id=property_id)
    else:
        form = BookingForm()

    return render(
        request,
        "bookings/create_booking.html",
        {"form": form, "property": property_obj},
    )


@login_required
@client_required
def create_viewing(request, property_id):
    property_obj = get_object_or_404(Property, property_id=property_id)

    available_slots = ViewingSlot.objects.filter(
        property=property_obj,
        is_available=True,
        is_booked=False,
        start_time__gte=timezone.now() + timedelta(hours=2),
    ).exists()

    if not available_slots:
        messages.warning(
            request, "На данный момент нет свободных слотов для просмотра."
        )
        return redirect("main:property_detail", property_id=property_id)

    if request.method == "POST":
        form = ViewingAppointmentForm(request.POST, property_id=property_id)
        if form.is_valid():
            viewing = form.save(commit=False)
            viewing.client = request.user
            viewing.property = property_obj
            viewing.status = ViewingStatus.objects.get(name="pending")
            viewing.save()
            messages.success(request, "Вы успешно записались на просмотр!")
            return redirect("main:property_detail", property_id=property_id)
    else:
        form = ViewingAppointmentForm(property_id=property_id)

    return render(
        request,
        "bookings/create_viewing.html",
        {"form": form, "property": property_obj},
    )


@login_required
@client_required
def toggle_favourite(request, property_id):
    property_obj = get_object_or_404(Property, property_id=property_id)
    favourite, created = Favourite.objects.get_or_create(
        client=request.user, property=property_obj
    )

    if not created:
        favourite.delete()
        messages.success(request, "Убрано из избранного")
    else:
        messages.success(request, "Добавлено в избранное")

    return redirect("main:property_detail", property_id=property_id)


@login_required
@client_required
def my_bookings(request):
    bookings = Booking.objects.filter(client=request.user)
    viewings = ViewingAppointment.objects.filter(client=request.user)
    favourites = Favourite.objects.filter(client=request.user)

    return render(
        request,
        "bookings/my_activities.html",
        {
            "bookings": bookings,
            "viewings": viewings,
            "favourites": favourites,
        },
    )
