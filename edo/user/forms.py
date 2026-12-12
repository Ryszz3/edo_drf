from django.contrib.auth import forms
from django.contrib.auth.forms import UserCreationForm

from .models import CustomUser


class CustomCreationForm(UserCreationForm):
    # Сброс ошибок формы при каждой ее инициализации
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["password1"].help_text = ""

    class Meta:
        model = CustomUser
        fields = ['email', 'first_name', 'last_name']