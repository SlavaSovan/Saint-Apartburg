from django.http import HttpResponseForbidden
from django.shortcuts import redirect
from functools import wraps


def realtor_required(view_func):
    """
    Декоратор для проверки, что пользователь является риелтором
    """

    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("users:login")

        if not hasattr(request.user, "realtor_id"):
            return HttpResponseForbidden("Доступ только для риелторов")

        return view_func(request, *args, **kwargs)

    return _wrapped_view


def client_required(view_func):
    """
    Декоратор для проверки, что пользователь является клиентом
    """

    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("users:login")

        if not hasattr(request.user, "client_id"):
            return HttpResponseForbidden("Доступ только для клиентов")

        return view_func(request, *args, **kwargs)

    return _wrapped_view
