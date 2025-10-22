from django.db import models
from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)
from django.contrib.auth.hashers import make_password, check_password


class AdministratorManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Email обязателен")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)
        return self.create_user(email, password, **extra_fields)


class Administrator(AbstractBaseUser, PermissionsMixin):
    """Кастомная модель администратора на основе стандартной User"""

    admin_id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=100, verbose_name="Имя")
    last_name = models.CharField(max_length=100, verbose_name="Фамилия")
    email = models.EmailField(unique=True, verbose_name="Email")
    image = models.ImageField(
        upload_to="administrators/%Y%m%d/",
        blank=True,
        null=True,
        verbose_name="Фото профиля",
    )
    is_staff = models.BooleanField(default=True, verbose_name="Доступ к админке")
    is_active = models.BooleanField(default=True, verbose_name="Активный")
    created_at = models.DateTimeField(auto_now_add=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["first_name", "last_name"]

    objects = AdministratorManager()

    class Meta:
        verbose_name = "Администратор"
        verbose_name_plural = "Администраторы"
        db_table = "users_administrator"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class BaseUser(models.Model):
    """Абстрактная базовая модель для всех кастомных пользователей"""

    first_name = models.CharField(max_length=100, verbose_name="Имя")
    last_name = models.CharField(max_length=100, verbose_name="Фамилия")
    email = models.EmailField(max_length=100, unique=True, verbose_name="Email")
    password = models.CharField(max_length=100, verbose_name="Пароль")
    image = models.ImageField(
        upload_to="users/%Y%m%d/", blank=True, null=True, verbose_name="Фото профиля"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    last_login = models.DateTimeField(
        blank=True, null=True, verbose_name="Последний вход"
    )

    class Meta:
        abstract = True

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def set_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)

    @property
    def is_authenticated(self):
        return True

    @property
    def is_anonymous(self):
        return False


class Client(BaseUser):
    """Модель клиента"""

    client_id = models.AutoField(primary_key=True)
    phone_number = models.CharField(max_length=40, verbose_name="Номер телефона")

    class Meta:
        verbose_name = "Клиент"
        verbose_name_plural = "Клиенты"
        db_table = "users_client"

    def save(self, *args, **kwargs):
        if self.pk is None:
            self.set_password(self.password)
        super().save(*args, **kwargs)


class Realtor(BaseUser):
    """Модель риелтора"""

    realtor_id = models.AutoField(primary_key=True)
    phone_number = models.CharField(max_length=40, verbose_name="Номер телефона")

    class Meta:
        verbose_name = "Риелтор"
        verbose_name_plural = "Риелторы"
        db_table = "users_realtor"

    def save(self, *args, **kwargs):
        if self.pk is None:
            self.set_password(self.password)
        super().save(*args, **kwargs)
