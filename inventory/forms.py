from django import forms
from .models import *
class stockform(forms.ModelForm):
    class Meta:
        model=Stock
        fields=['name','quantity']