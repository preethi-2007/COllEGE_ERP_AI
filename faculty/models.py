from django.db import models

DEPARTMENT_CHOICES = [
    ('CS','Computer Science'),('IT','Information Technology'),
    ('EC','Electronics & Communication'),('ME','Mechanical Engineering'),
    ('CE','Civil Engineering'),('MBA','Business Administration'),
    ('MCA','Master of Computer Applications'),
]

DESIGNATION_CHOICES = [
    ('professor','Professor'),('associate_professor','Associate Professor'),
    ('assistant_professor','Assistant Professor'),('lecturer','Lecturer'),
    ('hod','Head of Department'),
]

class Faculty(models.Model):
    faculty_id       = models.CharField(max_length=20, unique=True)
    first_name       = models.CharField(max_length=100)
    last_name        = models.CharField(max_length=100)
    email            = models.EmailField(unique=True)
    phone            = models.CharField(max_length=15)
    department       = models.CharField(max_length=10, choices=DEPARTMENT_CHOICES)
    designation      = models.CharField(max_length=30, choices=DESIGNATION_CHOICES)
    qualification    = models.CharField(max_length=200)
    experience_years = models.PositiveIntegerField(default=0)
    joining_date     = models.DateField()
    profile_photo    = models.ImageField(upload_to='faculty/photos/', blank=True, null=True)
    is_active        = models.BooleanField(default=True)
    created_at       = models.DateTimeField(auto_now_add=True)
    updated_at       = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Faculty'
        ordering = ['department','last_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.faculty_id})"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"


class Subject(models.Model):
    subject_code = models.CharField(max_length=20, unique=True)
    subject_name = models.CharField(max_length=200)
    department   = models.CharField(max_length=10, choices=DEPARTMENT_CHOICES)
    semester     = models.PositiveIntegerField()
    credits      = models.PositiveIntegerField(default=3)
    is_lab       = models.BooleanField(default=False)
    faculty      = models.ForeignKey(Faculty, on_delete=models.SET_NULL, null=True, blank=True, related_name='subjects')

    class Meta:
        ordering = ['department','semester','subject_name']

    def __str__(self):
        return f"{self.subject_code} - {self.subject_name}"
