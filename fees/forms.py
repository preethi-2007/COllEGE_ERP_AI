from django import forms
from .models import FeeStructure


class FeeStructureForm(forms.ModelForm):
    class Meta:
        model = FeeStructure
        fields = [
            'academic_year', 'department', 'semester', 'fee_type',
            'amount', 'due_date', 'late_fine_per_day', 'is_active',
        ]
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }
