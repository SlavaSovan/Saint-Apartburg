from django.urls import path
from . import views


app_name = "main"

urlpatterns = [
    path("", views.home_page, name="home_page"),
    path("catalog/", views.proprty_list, name="property_list"),
    path("catalog/<int:property_id>/", views.property_detail, name="property_detail"),
]
