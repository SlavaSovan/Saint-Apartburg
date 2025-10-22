from datetime import timedelta
from django import forms
from django.utils import timezone

from apps.main.models import Property
from .models import ViewingAppointment, Booking, ViewingSlot


class ViewingAppointmentForm(forms.ModelForm):
    viewing_slot = forms.ModelChoiceField(
        queryset=ViewingSlot.objects.none(),
        widget=forms.RadioSelect(attrs={"class": "form-check-input"}),
        label="Выберите время просмотра",
        empty_label=None,
    )

    class Meta:
        model = ViewingAppointment
        fields = ["viewing_slot", "comments"]
        widgets = {
            "comments": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        property_id = kwargs.pop("property_id", None)
        super().__init__(*args, **kwargs)

        if property_id:
            available_slots = ViewingSlot.objects.filter(
                property_id=property_id,
                is_available=True,
                is_booked=False,
                start_time__gte=timezone.now() + timedelta(hours=2),
            ).order_by("start_time")

            self.fields["viewing_slot"].queryset = available_slots


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ["start_date", "end_date"]
        widgets = {
            "start_date": forms.DateTimeInput(
                attrs={"class": "form-control", "type": "datetime-local"}
            ),
            "end_date": forms.DateTimeInput(
                attrs={"class": "form-control", "type": "datetime-local"}
            ),
        }
        labels = {
            "start_date": "Дата начала брони",
            "end_date": "Дата окончания брони",
        }


class RealtorPropertyForm(forms.ModelForm):
    """Форма для создания/редактирования объектов риелтором"""

    class Meta:
        model = Property
        fields = [
            "title",
            "description",
            "price",
            "district",
            "street",
            "house_number",
            "apart_number",
            "building_type",
            "layout_type",
            "area",
            "floor",
            "total_floors",
            "primary",
        ]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "price": forms.NumberInput(attrs={"class": "form-control"}),
            "district": forms.Select(attrs={"class": "form-control"}),
            "street": forms.TextInput(attrs={"class": "form-control"}),
            "house_number": forms.TextInput(attrs={"class": "form-control"}),
            "apart_number": forms.NumberInput(attrs={"class": "form-control"}),
            "building_type": forms.Select(attrs={"class": "form-control"}),
            "layout_type": forms.Select(attrs={"class": "form-control"}),
            "area": forms.NumberInput(attrs={"class": "form-control"}),
            "floor": forms.NumberInput(attrs={"class": "form-control"}),
            "total_floors": forms.NumberInput(attrs={"class": "form-control"}),
            "primary": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }


class BookingStatusForm(forms.ModelForm):
    """Форма для изменения статуса бронирования"""

    class Meta:
        model = Booking
        fields = ["status"]
        widgets = {
            "status": forms.Select(attrs={"class": "form-control"}),
        }


class ViewingStatusForm(forms.ModelForm):
    """Форма для изменения статуса записи на просмотр"""

    class Meta:
        model = ViewingAppointment
        fields = ["status"]
        widgets = {
            "status": forms.Select(attrs={"class": "form-control"}),
        }


class RealtorPropertyForm(forms.ModelForm):
    """Форма для создания/редактирования объектов риелтором"""

    class Meta:
        model = Property
        fields = [
            "title",
            "description",
            "price",
            "district",
            "street",
            "house_number",
            "apart_number",
            "building_type",
            "layout_type",
            "area",
            "floor",
            "total_floors",
            "primary",
        ]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "price": forms.NumberInput(attrs={"class": "form-control"}),
            "district": forms.Select(attrs={"class": "form-control"}),
            "street": forms.TextInput(attrs={"class": "form-control"}),
            "house_number": forms.TextInput(attrs={"class": "form-control"}),
            "apart_number": forms.NumberInput(attrs={"class": "form-control"}),
            "building_type": forms.Select(attrs={"class": "form-control"}),
            "layout_type": forms.Select(attrs={"class": "form-control"}),
            "area": forms.NumberInput(attrs={"class": "form-control"}),
            "floor": forms.NumberInput(attrs={"class": "form-control"}),
            "total_floors": forms.NumberInput(attrs={"class": "form-control"}),
            "primary": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }


class BookingStatusForm(forms.ModelForm):
    """Форма для изменения статуса бронирования"""

    class Meta:
        model = Booking
        fields = ["status"]
        widgets = {
            "status": forms.Select(attrs={"class": "form-control"}),
        }


class ViewingStatusForm(forms.ModelForm):
    """Форма для изменения статуса записи на просмотр"""

    class Meta:
        model = ViewingAppointment
        fields = ["status"]
        widgets = {
            "status": forms.Select(attrs={"class": "form-control"}),
        }


class ViewingSlotForm(forms.ModelForm):
    class Meta:
        model = ViewingSlot
        fields = ["property", "start_time", "end_time"]
        widgets = {
            "property": forms.Select(attrs={"class": "form-control"}),
            "start_time": forms.DateTimeInput(
                attrs={"class": "form-control", "type": "datetime-local"}
            ),
            "end_time": forms.DateTimeInput(
                attrs={"class": "form-control", "type": "datetime-local"}
            ),
        }
        labels = {
            "property": "Объект недвижимости",
            "start_time": "Начало слота",
            "end_time": "Конец слота",
        }


class BulkViewingSlotForm(forms.Form):
    property = forms.ModelChoiceField(
        queryset=Property.objects.all(),
        widget=forms.Select(attrs={"class": "form-control"}),
        label="Объект недвижимости",
    )
    start_date = forms.DateField(
        widget=forms.DateInput(attrs={"class": "form-control", "type": "date"}),
        label="Дата начала",
    )
    end_date = forms.DateField(
        widget=forms.DateInput(attrs={"class": "form-control", "type": "date"}),
        label="Дата окончания",
    )
    time_slots = forms.MultipleChoiceField(
        choices=[
            ("09:00", "09:00 - 10:00"),
            ("10:00", "10:00 - 11:00"),
            ("11:00", "11:00 - 12:00"),
            ("12:00", "12:00 - 13:00"),
            ("13:00", "13:00 - 14:00"),
            ("14:00", "14:00 - 15:00"),
            ("15:00", "15:00 - 16:00"),
            ("16:00", "16:00 - 17:00"),
            ("17:00", "17:00 - 18:00"),
            ("18:00", "18:00 - 19:00"),
        ],
        widget=forms.CheckboxSelectMultiple(attrs={"class": "checkbox-select"}),
        label="Временные слоты",
    )

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get("start_date")
        end_date = cleaned_data.get("end_date")

        if start_date and end_date:
            if start_date > end_date:
                raise forms.ValidationError(
                    "Дата начала не может быть позже даты окончания"
                )

            # Ограничиваем создание слотов на будущее
            if start_date < timezone.now().date():
                raise forms.ValidationError("Нельзя создавать слоты в прошлом")

        return cleaned_data
