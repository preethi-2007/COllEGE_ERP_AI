from django import forms
from .models import Student, DEPARTMENT_CHOICES
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
import datetime


class StudentSignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    roll_number = forms.CharField(max_length=20, required=False)
    first_name = forms.CharField(max_length=100, required=False)
    last_name = forms.CharField(max_length=100, required=False)
    department = forms.ChoiceField(choices=DEPARTMENT_CHOICES, required=False)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2', 'roll_number', 'first_name', 'last_name', 'department')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data.get('email')
        if commit:
            user.save()
            roll = self.cleaned_data.get('roll_number') or f"R-{user.username.upper()}"
            first = self.cleaned_data.get('first_name') or user.username
            last = self.cleaned_data.get('last_name') or ''
            dept = self.cleaned_data.get('department') or 'CS'
            Student.objects.create(
                user=user,
                roll_number=roll,
                admission_number=f"ADM-{roll}",
                first_name=first,
                last_name=last,
                email=self.cleaned_data.get('email') or '',
                phone='0000000000',
                date_of_birth=datetime.date(2000, 1, 1),
                gender='M',
                department=dept,
                semester=1,
                section='A',
                academic_year='2024-2025',
                admission_year=2024,
                admission_type='merit',
            )
        return user


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'roll_number', 'admission_number', 'first_name', 'last_name',
            'email', 'phone', 'date_of_birth', 'gender', 'blood_group',
            'department', 'semester', 'section', 'academic_year', 'admission_year',
            'admission_type', 'cgpa', 'active_backlogs',
            'address', 'city', 'state', 'pincode', 'guardian_name',
            'guardian_phone', 'guardian_relation', 'profile_photo',
        ]
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
            'admission_year': forms.NumberInput(attrs={'min': 2000, 'max': 2100}),
            'cgpa': forms.NumberInput(attrs={'step': '0.01'}),
        }
