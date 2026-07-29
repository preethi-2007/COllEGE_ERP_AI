from django.db import models
from django.contrib.auth.models import User


DEPARTMENT_CHOICES = [
    ('CS', 'Computer Science'),
    ('IT', 'Information Technology'),
    ('EC', 'Electronics & Communication'),
    ('ME', 'Mechanical Engineering'),
    ('CE', 'Civil Engineering'),
    ('MBA', 'Business Administration'),
    ('MCA', 'Master of Computer Applications'),
]

BLOOD_GROUP_CHOICES = [
    ('A+', 'A+'), ('A-', 'A-'),
    ('B+', 'B+'), ('B-', 'B-'),
    ('O+', 'O+'), ('O-', 'O-'),
    ('AB+', 'AB+'), ('AB-', 'AB-'),
]

ADMISSION_TYPE_CHOICES = [
    ('merit', 'Merit'),
    ('management', 'Management'),
    ('lateral', 'Lateral Entry'),
    ('nri', 'NRI'),
]


class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile', null=True, blank=True)
    roll_number = models.CharField(max_length=20, unique=True)
    admission_number = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=10, choices=[('M', 'Male'), ('F', 'Female'), ('O', 'Other')])
    blood_group = models.CharField(max_length=5, choices=BLOOD_GROUP_CHOICES, blank=True)

    # Academic info
    department = models.CharField(max_length=10, choices=DEPARTMENT_CHOICES)
    semester = models.PositiveIntegerField(default=1)
    section = models.CharField(max_length=5, default='A')
    academic_year = models.CharField(max_length=9)
    admission_year = models.PositiveIntegerField()
    admission_type = models.CharField(max_length=15, choices=ADMISSION_TYPE_CHOICES, default='merit')
    cgpa = models.DecimalField(max_digits=4, decimal_places=2, default=0.0)
    active_backlogs = models.PositiveIntegerField(default=0)

    # Personal
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)
    pincode = models.CharField(max_length=10, blank=True)
    profile_photo = models.ImageField(upload_to='students/photos/', blank=True, null=True)

    # Guardian
    guardian_name = models.CharField(max_length=200)
    guardian_phone = models.CharField(max_length=15)
    guardian_relation = models.CharField(max_length=50)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['department', 'semester', 'roll_number']

    def __str__(self):
        return f"{self.roll_number} — {self.first_name} {self.last_name}"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
