from django.db import models
from django.urls import reverse
from apps.users.models import Realtor


class District(models.Model):

    district_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, verbose_name="Название района", unique=True)

    class Meta:
        db_table: str = "district"
        verbose_name = "Район"
        verbose_name_plural = "Районы"

    def __str__(self):
        return self.name


class BuildingType(models.Model):

    building_type_id = models.AutoField(primary_key=True)
    building_type = models.CharField(
        max_length=50, verbose_name="Тип здания", unique=True
    )

    class Meta:
        db_table: str = "building_type"
        verbose_name = "Тип здания"
        verbose_name_plural = "Типы зданий"

    def __str__(self):
        return self.building_type


class LayoutType(models.Model):

    layout_type_id = models.AutoField(primary_key=True)
    layout_type = models.CharField(
        max_length=50, verbose_name="Тип планировки", unique=True
    )

    class Meta:
        db_table: str = "layout_type"
        verbose_name = "Тип планировки"
        verbose_name_plural = "Типы планировок"

    def __str__(self):
        return self.layout_type


class PropertyStatus(models.Model):

    proprty_status_id = models.AutoField(primary_key=True)
    status = models.CharField(max_length=20, verbose_name="Статус", unique=True)

    class Meta:
        db_table: str = "property_status"
        verbose_name = "Статус объекта"
        verbose_name_plural = "Статусы объектов"

    def __str__(self):
        return self.status


class Property(models.Model):

    property_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=100, verbose_name="Заголовок объявления")
    district = models.ForeignKey(
        District,
        related_name="properties",
        null=True,
        on_delete=models.SET_NULL,
        verbose_name="Район",
    )
    street = models.CharField(max_length=100, verbose_name="Улица")
    house_number = models.CharField(max_length=20, verbose_name="Номер дома")
    apart_number = models.IntegerField(verbose_name="Номер квартиры")
    price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Цена")
    building_type = models.ForeignKey(
        BuildingType,
        related_name="proprties",
        null=True,
        on_delete=models.SET_NULL,
        verbose_name="Тип здания",
    )
    layout_type = models.ForeignKey(
        LayoutType,
        related_name="properties",
        null=True,
        on_delete=models.SET_NULL,
        verbose_name="Тип планировки",
    )
    area = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Площадь")
    floor = models.IntegerField(verbose_name="Этаж")
    total_floors = models.IntegerField(verbose_name="Всего этажей")
    primary = models.BooleanField(verbose_name="Первичное", default=True)
    description = models.TextField(blank=True, null=True, verbose_name="Описание")
    realtor = models.ForeignKey(
        Realtor,
        related_name="properties",
        null=True,
        on_delete=models.SET_NULL,
        verbose_name="Риелтор",
    )
    status = models.ForeignKey(
        PropertyStatus,
        related_name="properties",
        null=True,
        on_delete=models.SET_NULL,
        verbose_name="Статус",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table: str = "property"
        verbose_name = "Объект недвижимости"
        verbose_name_plural = "Объекты недвижимости"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["property_id"]),
            models.Index(fields=["created_at"]),
        ]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("main:property_detail", args=[self.pk])


class PropertyImage(models.Model):
    image_id = models.AutoField(primary_key=True)
    property = models.ForeignKey(
        Property,
        related_name="images",
        on_delete=models.CASCADE,
        verbose_name="Объект недвижимости",
    )
    path = models.ImageField(
        upload_to="property_images/%Y%m%d",
        blank=True,
        verbose_name="Путь к изображению",
    )
    caption = models.CharField(
        max_length=50, verbose_name="Подпись", blank=True, null=True
    )
    order = models.IntegerField(default=0, verbose_name="Порядковый номер")

    class Meta:
        db_table: str = "property_image"
        verbose_name = "Изображение объекта"
        verbose_name_plural = "Изображения объектов"
        ordering = ["property_id", "order"]


class PropertyDocument(models.Model):
    document_id = models.AutoField(primary_key=True)
    property = models.ForeignKey(
        Property,
        related_name="documents",
        on_delete=models.CASCADE,
        verbose_name="Объект недвижимости",
    )
    document = models.FileField(
        upload_to="property_documents/%Y%m%d", verbose_name="Путь к документу"
    )
    caption = models.CharField(
        max_length=50, verbose_name="Подпись", blank=True, null=True
    )

    class Meta:
        db_table: str = "property_document"
        verbose_name = "Документ объекта"
        verbose_name_plural = "Документы объектов"
        ordering = ["property_id"]
