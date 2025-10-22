from django.contrib.auth.backends import BaseBackend
from .models import Client, Realtor


class CustomUserBackend(BaseBackend):
    """
    Основной бэкенд аутентификации для кастомных пользователей.
    Работает с Client и Realtor.
    """

    def authenticate(self, request, email=None, password=None, **kwargs):
        if email is None or password is None:
            return None

        for model in [Client, Realtor]:
            try:
                user = model.objects.get(email=email)
                if user.check_password(password):
                    return user
            except model.DoesNotExist:
                continue
        return None

    def get_user(self, user_id):
        for model in [Client, Realtor]:
            try:
                return model.objects.get(pk=user_id)
            except model.DoesNotExist:
                continue
        return None
