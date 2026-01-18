# app_name/forms.py
from django import forms
from .models import Person

class PersonForm(forms.ModelForm):
    class Meta:
        model = Person
        fields = ['name', 'address', 'age', 'dob', 'id_number', 'mobile_number']
        widgets = {
            'dob': forms.DateInput(attrs={'type': 'date'}),
        }
