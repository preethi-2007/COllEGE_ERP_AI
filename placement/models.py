from django.db import models
from students.models import Student


DRIVE_STATUS_CHOICES = [
    ('upcoming', 'Upcoming'),
    ('ongoing', 'Ongoing'),
    ('completed', 'Completed'),
    ('cancelled', 'Cancelled'),
]

APPLICATION_STATUS_CHOICES = [
    ('applied', 'Applied'),
    ('shortlisted', 'Shortlisted'),
    ('test_scheduled', 'Test Scheduled'),
    ('interview_scheduled', 'Interview Scheduled'),
    ('selected', 'Selected'),
    ('rejected', 'Rejected'),
    ('withdrawn', 'Withdrawn'),
]


class Company(models.Model):
    name = models.CharField(max_length=200)
    industry = models.CharField(max_length=100)
    website = models.URLField(blank=True)
    contact_person = models.CharField(max_length=100, blank=True)
    contact_email = models.EmailField(blank=True)
    contact_phone = models.CharField(max_length=15, blank=True)
    logo = models.ImageField(upload_to='placement/logos/', blank=True, null=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'Companies'
        ordering = ['name']

    def __str__(self):
        return self.name


class PlacementDrive(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='drives')
    job_title = models.CharField(max_length=200)
    job_description = models.TextField()
    package_lpa = models.DecimalField(max_digits=6, decimal_places=2)  # lakhs per annum
    package_max_lpa = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    eligible_departments = models.CharField(max_length=200)  # comma-separated
    eligible_semesters = models.CharField(max_length=50, default='8')
    min_cgpa = models.DecimalField(max_digits=4, decimal_places=2, default=6.0)
    max_backlogs = models.PositiveIntegerField(default=0)
    drive_date = models.DateField()
    last_apply_date = models.DateField()
    venue = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=DRIVE_STATUS_CHOICES, default='upcoming')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-drive_date']

    def __str__(self):
        return f"{self.company.name} — {self.job_title} ({self.drive_date})"


class PlacementApplication(models.Model):
    drive = models.ForeignKey(PlacementDrive, on_delete=models.CASCADE, related_name='applications')
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='placement_applications')
    status = models.CharField(max_length=25, choices=APPLICATION_STATUS_CHOICES, default='applied')
    applied_on = models.DateTimeField(auto_now_add=True)
    test_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    interview_date = models.DateField(null=True, blank=True)
    offer_letter = models.FileField(upload_to='placement/offers/', blank=True, null=True)
    remarks = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['drive', 'student']
        ordering = ['-applied_on']

    def __str__(self):
        return f"{self.student} → {self.drive.company.name} | {self.status}"


class PlacementRecord(models.Model):
    """Final confirmed placement — one row per placed student."""
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='placement_record')
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    job_title = models.CharField(max_length=200)
    package_lpa = models.DecimalField(max_digits=6, decimal_places=2)
    offer_date = models.DateField()
    joining_date = models.DateField(null=True, blank=True)
    offer_letter = models.FileField(upload_to='placement/confirmed/', blank=True, null=True)

    class Meta:
        ordering = ['-offer_date']

    def __str__(self):
        return f"{self.student} | {self.company} | ₹{self.package_lpa}L"