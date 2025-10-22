from django.urls import path
from . import views

app_name = "reviews"

urlpatterns = [
    path("", views.all_reviews, name="all_reviews"),
    path("create/", views.create_review, name="create_review"),
]
