from django import forms
from .models import Faculty


class FacultyForm(forms.ModelForm):
    class Meta:
        model = Faculty
        fields = [
            'faculty_id', 'first_name', 'last_name', 'email', 'phone',
            'department', 'designation', 'qualification', 'experience_years',
            'joining_date', 'profile_photo', 'is_active',
        ]
        widgets = {
            'joining_date': forms.DateInput(attrs={'type': 'date'}),
        }
