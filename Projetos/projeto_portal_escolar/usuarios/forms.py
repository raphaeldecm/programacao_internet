from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import Group, User


class UsuarioForm(UserCreationForm):

    grupo = forms.ModelChoiceField(
        queryset=Group.objects.all(),
        label="Perfil de usuário",
        required=True
    )

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'password1',
            'password2'
          ]