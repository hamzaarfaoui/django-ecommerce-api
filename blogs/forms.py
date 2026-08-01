from django import forms
from .models import Book

class SearchForm(forms.Form):
    keyword = forms.CharField(
        required=False,
        label="Recherche",
        widget=forms.TextInput(attrs={
            'placeholder': 'Titre ou description...',
            'class': 'form-control'
        })
    )
    category = forms.ChoiceField(
        choices=[('', 'Toutes les catégories')] + Book.x,
        required=False,
        label="Catégorie",
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    price_min = forms.DecimalField(
        required=False,
        min_value=0,
        label="Prix min",
        widget=forms.NumberInput(attrs={'placeholder': '0', 'class': 'form-control', 'step': '0.5'})
    )
    price_max = forms.DecimalField(
        required=False,
        min_value=0,
        label="Prix max",
        widget=forms.NumberInput(attrs={'placeholder': 'Max', 'class': 'form-control', 'step': '0.5'})
    )
