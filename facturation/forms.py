from django import forms
from .models import Facture

class FactureForm(forms.ModelForm):
    class Meta:
        model = Facture
        fields = ['consultations', 'montant_total', 'montant_paye', 'statut', 'notes']
        widgets = {
            'consultations': forms.CheckboxSelectMultiple(),
            'montant_total': forms.NumberInput(attrs={'class': 'form-control'}),
            'montant_paye': forms.NumberInput(attrs={'class': 'form-control'}),
            'statut': forms.Select(attrs={'class': 'form-select'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
