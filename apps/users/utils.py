from .models import Client, Realtor, Administrator


def get_user_by_email(email):
    """
    Находит пользователя по email в любой модели
    """
    for model in [Client, Realtor, Administrator]:
        try:
            return model.objects.get(email=email)
        except model.DoesNotExist:
            continue
    return None
