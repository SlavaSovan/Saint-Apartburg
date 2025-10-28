from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404
from .models import Property, PropertyStatus, District, BuildingType, LayoutType
from .filters import PropertyFilter


def home_page(request):
    try:
        active_status = PropertyStatus.objects.get(status="active")
        latest_properties = (
            Property.objects.filter(status_id=active_status)
            .select_related(
                "district",
                "building_type",
                "layout_type",
                "status",
            )
            .prefetch_related("images")
            .order_by("-created_at")[:4]
        )
    except PropertyStatus.DoesNotExist:
        latest_properties = Property.objects.none()

    context = {"latest_properties": latest_properties}
    return render(request, "main/index/index.html", context)


def property_detail(request, property_id):
    try:
        active_status = PropertyStatus.objects.get(status="active")
        property_obj = get_object_or_404(
            Property.objects.select_related(
                "district",
                "building_type",
                "layout_type",
                "status",
            ).prefetch_related("images", "documents"),
            pk=property_id,
            status=active_status,
        )
    except PropertyStatus.DoesNotExist:
        property_obj = Property.objects.none()

    try:
        similar_properties = (
            Property.objects.filter(
                district=property_obj.district_id,
                layout_type=property_obj.layout_type_id,
                status=active_status,
            )
            .select_related(
                "district",
                "building_type",
                "layout_type",
                "status",
            )
            .exclude(pk=property_id)[:4]
        )
    except PropertyStatus.DoesNotExist:
        similar_properties = Property.objects.none()

    is_favourite = False

    if request.user.is_authenticated and hasattr(request.user, "client_id"):
        is_favourite = request.user.favourite_set.filter(property=property_obj).exists()

    context = {
        "property": property_obj,
        "similar_properties": similar_properties,
        "is_favourite": is_favourite,
    }
    return render(request, "main/property/detail.html", context)


def proprty_list(request):
    try:
        active_status = PropertyStatus.objects.get(status="active")
        properties = Property.objects.filter(status_id=active_status).select_related(
            "district",
            "building_type",
            "layout_type",
            "status",
        )
    except PropertyStatus.DoesNotExist:
        properties = Property.objects.none()

    property_filter = PropertyFilter(request.GET, queryset=properties)
    properties = property_filter.qs
    # Получаем значение по ключу q, либо "", если нет q= в URL
    query = request.GET.get("q", "")
    paginator = Paginator(properties, 10)

    context = {
        "properties": properties,
        "filter": property_filter,
        "query": query,  # Для отображения в форме
    }
    return render(request, "main/property/list.html", context)
