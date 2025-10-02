from django.shortcuts import render, get_object_or_404
from .models import Property, PropertyStatus, District, BuildingType, LayoutType
from .filters import PropertyFilter


def home_page(request):
    try:
        active_status = PropertyStatus.objects.get(status="active")
        latest_properties = (
            Property.objects.filter(status_id=active_status)
            .select_related(
                "district_id",
                "building_type_id",
                "layout_type_id",
                "status_id",
            )
            .prefetch_related("images")
            .order_by("-created_at")[:6]
        )
    except PropertyStatus.DoesNotExist:
        latest_properties = Property.objects.none()

    context = {"latest_properties": latest_properties}
    return render(request, "main/index/index.html", context)


def property_detail(request, property_id):
    active_status = PropertyStatus.objects.get(status="active")
    property_obj = get_object_or_404(
        Property.objects.select_related(
            "district_id",
            "building_type_id",
            "layout_type_id",
            "status_id",
        ).prefetch_related("images", "documents"),
        pk=property_id,
        status=active_status,
    )

    similar_properties = (
        Property.objects.filter(
            district=property_obj.district_id,
            layout_type=property_obj.layout_type_id,
            status=active_status,
        )
        .select_related(
            "district_id",
            "building_type_id",
            "layout_type_id",
            "status_id",
        )
        .exclude(pk=property_id)[:4]
    )

    context = {
        "property": property_obj,
        "similar_properties": similar_properties,
    }
    return render(request, "main/properties/property_detail.html", context)


def proprty_list(request):
    active_status = PropertyStatus.objects.get(status="active")
    properties = Property.objects.filter(status_id=active_status).select_related(
        "district_id",
        "building_type_id",
        "layout_type_id",
        "status_id",
    )

    property_filter = PropertyFilter(request.GET, queryset=properties)
    properties = property_filter.qs
    # Получаем значение по ключу q, либо "", если нет q= в URL
    query = request.GET.get("q", "")

    context = {
        "properties": properties,
        "filter": property_filter,
        "query": query,  # Для отображения в форме
    }
    return render(request, "main/properties/property_list.html", context)
