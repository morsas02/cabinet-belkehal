from django import forms
from .models import Consultation

class ConsultationForm(forms.ModelForm):
    class Meta:
        model = Consultation
        fields = ['diagnostic', 'traitement', 'dent', 'acte', 'cout']
        widgets = {
            'diagnostic': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'traitement': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'dent': forms.Select(attrs={'class': 'form-select'}),
            'acte': forms.Select(attrs={'class': 'form-select'}),
            'cout': forms.NumberInput(attrs={'class': 'form-control'}),
        }
