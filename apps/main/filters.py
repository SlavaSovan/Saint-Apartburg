import django_filters
from .models import Property, District, BuildingType, LayoutType


class PropertyFilter(django_filters.FilterSet):

    class Meta:
        model = Property

    min_price = django_filters.NumberFilter(
        field_name="price", lookup_expr="gte", label="Цена от"
    )
    max_price = django_filters.NumberFilter(
        field_name="price", lookup_expr="lte", label="Цена до"
    )

    district = django_filters.ModelMultipleChoiceFilter(
        queryset=District.objects.all(),
        empty_label="Все районы",
        label="Район",
    )

    building_type = django_filters.ModelMultipleChoiceFilter(
        queryset=BuildingType.objects.all(),
        empty_label="Все типы зданий",
        label="Тип здания",
    )

    layout_type = django_filters.ModelMultipleChoiceFilter(
        queryset=LayoutType.objects.all(),
        empty_label="Все типы планировок",
        label="Тип планировки",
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
