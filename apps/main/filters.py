import django_filters
from django.db.models import Q
from django import forms

from .models import Property, District, BuildingType, LayoutType


class PropertyFilter(django_filters.FilterSet):

    class Meta:
        model = Property
        fields = []

    min_price = django_filters.NumberFilter(
        field_name="price", lookup_expr="gte", label="Цена от"
    )
    max_price = django_filters.NumberFilter(
        field_name="price", lookup_expr="lte", label="Цена до"
    )

    district = django_filters.ModelMultipleChoiceFilter(
        queryset=District.objects.all(),
        label="Район",
        widget=forms.CheckboxSelectMultiple(attrs={"class": "checkbox-select"}),
    )

    building_type = django_filters.ModelMultipleChoiceFilter(
        queryset=BuildingType.objects.all(),
        label="Тип здания",
        widget=forms.CheckboxSelectMultiple(attrs={"class": "checkbox-select"}),
    )

    layout_type = django_filters.ModelMultipleChoiceFilter(
        queryset=LayoutType.objects.all(),
        label="Тип планировки",
        widget=forms.CheckboxSelectMultiple(attrs={"class": "checkbox-select"}),
    )

    area_min = django_filters.NumberFilter(
        field_name="area", lookup_expr="gte", label="Площадь от (м²)"
    )
    area_max = django_filters.NumberFilter(
        field_name="area", lookup_expr="lte", label="Площадь до (м²)"
    )

    floor_min = django_filters.NumberFilter(
        field_name="floor", lookup_expr="gte", label="Этаж от"
    )
    floor_max = django_filters.NumberFilter(
        field_name="floor", lookup_expr="lte", label="Этаж до"
    )

    SORT_CHOICES = [
        ("-created_at", "Сначала новые"),
        ("created_at", "Сначала старые"),
        ("price", "Цена по возрастанию"),
        ("-price", "Цена по убыванию"),
        ("area", "Площадь по возрастанию"),
        ("-area", "Площадь по убыванию"),
    ]
    ordering = django_filters.OrderingFilter(
        choices=SORT_CHOICES,
        label="Сортировка",
        empty_label="По умолчанию",
    )

    BOOLEAN_CHOICES = [
        ("true", "Первичное"),
        ("false", "Вторичное"),
    ]
    primary = django_filters.ChoiceFilter(
        choices=BOOLEAN_CHOICES, method="filter_primary", label="Тип жилья"
    )

    q = django_filters.CharFilter(method="filter_search", label="Поиск")

    def filter_primary(self, queryset, name, value):
        if value == "true":
            return queryset.filter(primary=True)
        elif value == "false":
            return queryset.filter(primary=False)
        else:
            return queryset

    def filter_search(self, queryset, name, value):
        return queryset.filter(
            Q(title__icontains=value) | Q(description__icontains=value)
        )
