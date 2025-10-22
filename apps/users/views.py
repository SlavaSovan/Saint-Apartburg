from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from .models import Client, Realtor
from .forms import ClientRegistrationForm, LoginForm, ClientEditForm


def register(request):
    if request.method == "POST":
        form = ClientRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            auth_login(request, user, backend="apps.users.backends.CustomUserBackend")
            return redirect("main:home_page")
    else:
        form = ClientRegistrationForm()
    return render(request, "users/register.html", {"form": form})


def login(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                request,
                email=form.cleaned_data["email"].strip().lower(),
                password=form.cleaned_data["password"],
            )
            if user is not None:
                auth_login(
                    request, user, backend="apps.users.backends.CustomUserBackend"
                )
                messages.success(request, "Вход выполнен успешно!")
                return redirect("main:home_page")
            else:
                messages.error(request, "Неверный email или пароль")
                return render(request, "users/login.html", {"form": form})
    else:
        form = LoginForm()

    return render(request, "users/login.html", {"form": form})


def logout(request):
    auth_logout(request)
    messages.success(request, "Вы вышли из системы")
    return redirect("main:home_page")


@login_required
def profile(request):
    user = request.user
    if request.method == "POST":
        form = ClientEditForm(request.POST, request.FILES, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, "Профиль успешно обновлен!")
            return redirect("users:profile")
    else:
        form = ClientEditForm(instance=user)

    return render(request, "users/profile.html", {"form": form, "user": user})
