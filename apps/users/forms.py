from django import forms
from .models import Client, Realtor, Administrator


class ClientRegistrationForm(forms.Form):
    first_name = forms.CharField(
        max_length=30,
        widget=forms.TextInput(attrs={"class": "form-control"}),
        label="Имя",
    )
    last_name = forms.CharField(
        max_length=30,
        widget=forms.TextInput(attrs={"class": "form-control"}),
        label="Фамилия",
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={"class": "form-control"}), label="Email"
    )
    phone_number = forms.CharField(
        max_length=15,
        required=False,
        widget=forms.TextInput(attrs={"class": "form-control"}),
        label="Телефон",
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={"class": "form-control"}), label="Пароль"
    )
    password_confirm = forms.CharField(
        widget=forms.PasswordInput(attrs={"class": "form-control"}),
        label="Подтверждение пароля",
    )

    def clean_email(self):
        email = self.cleaned_data["email"]
        if Client.objects.filter(email=email).exists():
            raise forms.ValidationError("Этот email уже зарегистрирован")
        if Realtor.objects.filter(email=email).exists():
            raise forms.ValidationError("Этот email уже зарегистрирован")
        if Administrator.objects.filter(email=email).exists():
            raise forms.ValidationError("Этот email уже зарегистрирован")
        return email

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password_confirm = cleaned_data.get("password_confirm")

        if password and password_confirm and password != password_confirm:
            raise forms.ValidationError("Пароли не совпадают")

        return cleaned_data

    def save(self):
        user = Client.objects.create(
            first_name=self.cleaned_data["first_name"],
            last_name=self.cleaned_data["last_name"],
            email=self.cleaned_data["email"],
            phone_number=self.cleaned_data["phone_number"],
            # image можно добавить если нужно
        )
        user.set_password(self.cleaned_data["password"])
        user.save()
        return user


class LoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={"class": "form-control", "placeholder": "Email"}
        ),
        label="Email",
    )
    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={"class": "form-control", "placeholder": "Пароль"}
        ),
        label="Пароль",
    )


class ClientEditForm(forms.ModelForm):
    delete_image = forms.BooleanField(
        required=False,
        widget=forms.CheckboxInput(attrs={"class": "form-check-input"}),
        label="Удалить изображение",
    )

    class Meta:
        model = Client
        fields = ["first_name", "last_name", "phone_number", "image"]
        widgets = {
            "image": forms.FileInput(
                attrs={"class": "form-control", "accept": "image/*"}
            ),
            "first_name": forms.TextInput(attrs={"class": "form-control"}),
            "last_name": forms.TextInput(attrs={"class": "form-control"}),
            "phone_number": forms.TextInput(attrs={"class": "form-control"}),
        }

    def save(self, commit=True):
        instance = super().save(commit=False)

        if self.cleaned_data.get("delete_image"):
            if instance.image:
                instance.image.delete(save=False)
                instance.image = None

        if commit:
            instance.save()

        return instance
