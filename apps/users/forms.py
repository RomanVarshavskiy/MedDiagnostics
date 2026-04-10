from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import User


class CustomUserCreationForm(UserCreationForm):
    phone = forms.CharField(
        max_length=15,
        required=False,
        help_text="Необязательное поле.",
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Введите ваш номер телефона"}),
    )
    username = forms.CharField(
        max_length=50,
        required=True,
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Имя пользователя"}),
    )
    date_of_birth = forms.DateField(
        required=False,
        help_text="Необязательное поле.",
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Укажите дату рождения"}),
    )
    usable_password = None

    class Meta:
        model = User
        fields = ("email", "phone", "date_of_birth", "password1", "password2")
        widgets = {
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "Электронная почта"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for f in self.fields.values():
            f.label = ""  # скрыть label
        self.fields["password1"].help_text = ""
        self.fields["password1"].widget = forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Пароль"})

        self.fields["password2"].help_text = ""
        self.fields["password2"].widget = forms.PasswordInput(
            attrs={"class": "form-control", "placeholder": "Подтвердите пароль"}
        )


class CustomUserLoginForm(AuthenticationForm):
    email = forms.CharField(
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Электронная почта"})
    )
    password = forms.CharField(widget=forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Пароль"}))

    class Meta:
        model = User
        fields = ("email", "password1")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for f in self.fields.values():
            f.label = ""  # скрыть label
        self.fields["email"].help_text = ""
        self.fields["password"].help_text = ""


class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ("email", "phone", "date_of_birth", "avatar",)
        widgets = {
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "Электронная почта"}),
            "username": forms.TextInput(attrs={"class": "form-control", "placeholder": "Имя пользователя"}),
            "date_of_birth": forms.TextInput(attrs={"class": "form-control", "placeholder": "Дата рождения"}),
            "phone": forms.TextInput(attrs={"class": "form-control", "placeholder": "Телефон"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for f in self.fields.values():
            f.label = ""
