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

    def filter_my_reviews(self, queryset, name, value):
        if (
            value
            and hasattr(self, "request")
            and self.request is not None
            and hasattr(self.request, "user")
            and self.request.user.is_authenticated
        ):
            try:
                if hasattr(self.request.user, "client_id"):
                    user = self.request.user
                return queryset.filter(client=user)
            except Exception:
                return queryset
        return queryset

    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop("request", None)
        super().__init__(*args, **kwargs)
