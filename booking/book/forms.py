from django import forms
from .models import Counselor
class CounselorForm(forms.ModelForm):
    class Meta:
        model = Counselor
        fields = ['name', 'email', 'phone_number', 'date', 'time', 'specialisation']
        widgets={
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'})
        }
        