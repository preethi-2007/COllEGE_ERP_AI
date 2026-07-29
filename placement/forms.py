from django import forms
from .models import PlacementDrive


class PlacementDriveForm(forms.ModelForm):
    class Meta:
        model = PlacementDrive
        fields = [
            'company', 'job_title', 'job_description', 'package_lpa',
            'package_max_lpa', 'eligible_departments', 'eligible_semesters',
            'min_cgpa', 'max_backlogs', 'drive_date', 'last_apply_date',
            'venue', 'status',
        ]
        widgets = {
            'drive_date': forms.DateInput(attrs={'type': 'date'}),
            'last_apply_date': forms.DateInput(attrs={'type': 'date'}),
        }
