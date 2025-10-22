from django import forms
from .models import Review


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["rating", "title", "content"]
        widgets = {
            "rating": forms.Select(attrs={"class": "form-control"}),
            "title": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Заголовок отзыва"}
            ),
            "content": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Текст отзыва",
                }
            ),
        }
        labels = {
            "rating": "Оценка",
            "title": "Заголовок",
            "content": "Текст отзыва",
        }
