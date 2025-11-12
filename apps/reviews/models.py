from django.db import models
from apps.users.models import Client


class Review(models.Model):
    review_id = models.AutoField(primary_key=True)
    client = models.ForeignKey(
        Client,
        on_delete=models.CASCADE,
        verbose_name="Клиент",
    )
    rating = models.IntegerField(
        choices=[(i, i) for i in range(1, 6)],
        verbose_name="Рейтинг",
    )
    title = models.CharField(
        max_length=100, verbose_name="Заголовок отзыва", blank=True
    )
    content = models.TextField(verbose_name="Текст отзыва", null=True, blank=True)
    is_approved = models.BooleanField(default=False, verbose_name="Одобрен")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table: str = "review"
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Отзыв от {self.client}: {self.title}"
