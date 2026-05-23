from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from ManageCash.models import *

class RegistrationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class LoginForm(AuthenticationForm):
    pass

class UpdateProfile(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email']

class AddCashForm(forms.ModelForm):
    class Meta:
        model = AddCash
        fields = '__all__'
        exclude = ['user']

        widgets={
            'datetime' : forms.DateTimeInput(attrs = {
                'type' : 'datetime-local',
            })
        }

class ExpenceForm(forms.ModelForm):
    class Meta:
        model = Expence
        fields = '__all__'
        exclude = ['user']
        widgets = {
            'datetime' : forms.DateTimeInput(attrs = {
                'type' : 'datetime-local',
            })
        }