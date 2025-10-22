from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Avg
from django.core.paginator import Paginator
from .models import Review
from .forms import ReviewForm
from .filters import ReviewFilter

from apps.users.decorators import client_required


def all_reviews(request):
    """Страница со всеми отзывами о компании"""
    reviews = Review.objects.filter(is_approved=True).select_related("client")

    review_filter = ReviewFilter(request.GET, queryset=reviews, request=request)
    filtered_reviews = review_filter.qs

    total_reviews = Review.objects.filter(is_approved=True).count()
    average_rating = (
        Review.objects.filter(is_approved=True).aggregate(Avg("rating"))["rating__avg"]
        or 0
    )
    paginator = Paginator(filtered_reviews, 10)

    context = {
        "reviews": filtered_reviews,
        "filter": review_filter,
        "total_reviews": total_reviews,
        "average_rating": round(average_rating, 1),
    }

    return render(request, "reviews/all_reviews.html", context)


@login_required
@client_required
def create_review(request):
    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.client = request.user
            review.save()
            messages.success(request, "Отзыв успешно отправлен на модерацию!")
            return redirect("reviews:all_reviews")
    else:
        form = ReviewForm()

    return render(request, "reviews/create_review.html", {"form": form})
