from django import forms
from .models import Employee


class EmployeeForm(forms.ModelForm):
    """Form for creating and updating employees."""
    
    class Meta:
        model = Employee
        fields = ['name', 'role']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter employee name'
            }),
            'role': forms.Select(attrs={
                'class': 'form-control'
            }),
        }
