from django import forms
from .models import Login

class LoginForm(forms.ModelForm):
    #username = forms.CharField(max_length=100, label='Username', required=True)
    #password = forms.CharField(max_length=100, widget=forms.PasswordInput, label='Password')
    class Meta:
        model = Login
        fields = ['username', 'password'] #fields = '__all__'
        labels = {
            'username': 'Username',
        }