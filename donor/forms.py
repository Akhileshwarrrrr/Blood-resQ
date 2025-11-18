from django import forms
from django.contrib.auth.models import User
from . import models


class DonorUserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username', 'password']
        widgets = {
            'password': forms.PasswordInput()
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            field.required = True
            # ensure widget has attrs dict
            attrs = field.widget.attrs
            attrs.setdefault('required', True)
            # add a sensible placeholder if none
            if not attrs.get('placeholder'):
                attrs['placeholder'] = name.replace('_', ' ').title()

class DonorForm(forms.ModelForm):
    BLOOD_CHOICES = [
        ('','Select blood group'),
        ('A+','A+'),('A-','A-'),('B+','B+'),('B-','B-'),
        ('AB+','AB+'),('AB-','AB-'),('O+','O+'),('O-','O-'),
    ]

    bloodgroup = forms.ChoiceField(choices=BLOOD_CHOICES, widget=forms.Select(), required=True)

    class Meta:
        model=models.Donor
        fields=['bloodgroup','address','mobile']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            field.required = True
            attrs = field.widget.attrs
            attrs.setdefault('required', True)
            if not attrs.get('placeholder'):
                attrs['placeholder'] = name.replace('_', ' ').title()

class DonationForm(forms.ModelForm):
    class Meta:
        model=models.BloodDonate
        fields=['age','bloodgroup','disease','unit']
