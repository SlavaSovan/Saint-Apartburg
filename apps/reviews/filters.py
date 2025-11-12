import django_filters
from django import forms
from .models import Review


class ReviewFilter(django_filters.FilterSet):
    my_reviews = django_filters.BooleanFilter(
        label="Только мои отзывы",
        widget=forms.CheckboxInput(attrs={"class": "form-check-input"}),
        method="filter_my_reviews",
    )

    ORDERING_CHOICES = [
        ("created_at", "Сначала старые"),
        ("-rating", "Сначала высокие оценки"),
        ("rating", "Сначала низкие оценки"),
    ]

    ordering = django_filters.OrderingFilter(
        choices=ORDERING_CHOICES,
        label="Сортировка",
        empty_label="Сначала новые",
    )

    class Meta:
        model = Review
        fields = ["ordering"]

    def __init__(self, *args, **kwargs):
        request = kwargs.pop("request", None)
        super().__init__(*args, **kwargs)

        def filter_my_reviews(queryset, name, value):
            print(f"DEBUG: request={request}")

            if not value:
                return queryset

            if request is None:
                return queryset

            if not request.user.is_authenticated:
                return queryset

            user = request.user
            if not hasattr(user, "client_id"):
                return queryset

            return queryset.filter(client_id=user.client_id)

        self.filters["my_reviews"].method = filter_my_reviews

    my_reviews = django_filters.BooleanFilter(
        label="Только мои отзывы",
        widget=forms.CheckboxInput(attrs={"class": "form-check-input"}),
    )
