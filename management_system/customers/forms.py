from django import forms
from .models import Customer


class CustomerForm(forms.ModelForm):
    """Form for creating and updating customers."""
    
    class Meta:
        model = Customer
        fields = ['name', 'phone', 'email', 'employee']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter customer name'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address'
            }),
            'employee': forms.Select(attrs={
                'class': 'form-control'
            }),
        }
