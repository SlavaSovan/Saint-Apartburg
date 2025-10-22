from django.contrib import admin
from .models import (
    District,
    BuildingType,
    LayoutType,
    PropertyStatus,
    Property,
    PropertyImage,
    PropertyDocument,
)


@admin.register(District)
class DistrictAdmin(admin.ModelAdmin):
    list_display = ("district_id", "name")


@admin.register(BuildingType)
class BuildingTypeAdmin(admin.ModelAdmin):
    list_display = ("building_type_id", "building_type")


@admin.register(LayoutType)
class LayoutTypeAdmin(admin.ModelAdmin):
    list_display = ("layout_type_id", "layout_type")


@admin.register(PropertyStatus)
class PropertyStatusAdmin(admin.ModelAdmin):
    list_display = ("proprty_status_id", "status")


class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 1
    max_num = 16
    fields = ("path", "caption", "order")
    verbose_name = "Изображение"
    verbose_name_plural = "Изображения"


class PropertyDocumentInline(admin.TabularInline):
    model = PropertyDocument
    extra = 1
    max_num = 16
    fields = ("document", "caption")
    verbose_name = "Документ"
    verbose_name_plural = "Документы"


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = (
        "property_id",
        "title",
        "price",
        "area",
        "floor",
        "status_id",
        "created_at",
    )
    list_display_links = ("property_id", "title")
    list_filter = ["created_at"]
    search_fields = ["title", "description"]
    readonly_fields = ["created_at"]
    ordering = ["-created_at"]

    fieldsets = (
        (
            "Основная информация",
            {"fields": ("title", "description", "price", "status")},
        ),
        (
            "Адрес",
            {"fields": ("district", "street", "house_number", "apart_number")},
        ),
        (
            "Характеристики",
            {
                "fields": (
                    "building_type",
                    "layout_type",
                    "area",
                    "floor",
                    "total_floors",
                    "primary",
                )
            },
        ),
        ("Ответственный", {"fields": ("realtor",)}),
        ("Даты", {"fields": ("created_at",), "classes": ("collapse",)}),
    )

    inlines = [PropertyImageInline, PropertyDocumentInline]
