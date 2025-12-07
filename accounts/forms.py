from django.contrib.auth.forms import UserCreationForm , PasswordChangeForm
from django.contrib.auth.models import User
from django import forms

class Registerform(UserCreationForm):
    class Meta:
        model=User
        fields =['username','password1','password2','email']

class logform(forms.Form):
    username=forms.CharField(max_length=100)
    password=forms.CharField(max_length=100)

class chagepassform(PasswordChangeForm):
    old_password = forms.CharField(
        label="Old Password",
        widget=forms.PasswordInput(attrs={
            "class": "input-field",
            "placeholder": "Enter old password"
        })
    )

    new_password1 = forms.CharField(
        label="New Password",
        widget=forms.PasswordInput(attrs={
            "class": "input-field",
            "placeholder": "Enter new password"
        })
    )

    new_password2 = forms.CharField(
        label="Confirm New Password",
        widget=forms.PasswordInput(attrs={
            "class": "input-field",
            "placeholder": "Confirm new password"
        })
    )
    