from getpass import getpass
from django.core.management.base import BaseCommand
from apps.users.models import Administrator


class Command(BaseCommand):
    help = "Простое создание администратора"

    def handle(self, *args, **options):
        self.stdout.write("Создание администратора...")

        first_name = input("Имя: ")
        last_name = input("Фамилия: ")
        email = input("Email: ")
        password = getpass("Пароль: ")
        password_confirm = getpass("Повторите пароль: ")

        if password != password_confirm:
            self.stdout.write(self.style.ERROR("Пароли не совпадают!"))
            return

        if Administrator.objects.filter(email=email).exists():
            self.stdout.write(
                self.style.ERROR("Администратор с таким email уже существует!")
            )
            return

        admin = Administrator.objects.create_user(
            email=email, first_name=first_name, last_name=last_name, password=password
        )
        admin.is_staff = True
        admin.is_superuser = True
        admin.save()

        self.stdout.write(self.style.SUCCESS("Администратор создан успешно!"))
