from django import forms
from .models import Timetable


class TimetableForm(forms.ModelForm):
    class Meta:
        model = Timetable
        fields = [
            'department', 'semester', 'section', 'academic_year',
            'day', 'period', 'subject', 'faculty',
            'room_number', 'is_lab', 'effective_from', 'effective_to',
        ]
        widgets = {
            'effective_from': forms.DateInput(attrs={'type': 'date'}),
            'effective_to': forms.DateInput(attrs={'type': 'date'}),
        }
