from django.db import models
from students.models import Student
from faculty.models import Subject, Faculty

STATUS_CHOICES = [
    ('present','Present'),('absent','Absent'),
    ('late','Late'),('excused','Excused'),
]

class AttendanceSession(models.Model):
    subject    = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='sessions')
    faculty    = models.ForeignKey(Faculty, on_delete=models.SET_NULL, null=True, related_name='sessions')
    date       = models.DateField()
    start_time = models.TimeField()
    end_time   = models.TimeField()
    department = models.CharField(max_length=10)
    semester   = models.PositiveIntegerField()
    notes      = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date','-start_time']
        unique_together = ['subject','date','start_time']

    def __str__(self):
        return f"{self.subject} | {self.date} {self.start_time}"


class Attendance(models.Model):
    session  = models.ForeignKey(AttendanceSession, on_delete=models.CASCADE, related_name='records')
    student  = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendance_records')
    status   = models.CharField(max_length=10, choices=STATUS_CHOICES, default='absent')
    remarks  = models.CharField(max_length=200, blank=True)
    marked_at= models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['session','student']
        ordering = ['session']

    def __str__(self):
        return f"{self.student} | {self.session.date} | {self.status}"


class AttendanceSummary(models.Model):
    student       = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendance_summaries')
    subject       = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='attendance_summaries')
    month         = models.PositiveIntegerField()
    year          = models.PositiveIntegerField()
    total_classes = models.PositiveIntegerField(default=0)
    present_count = models.PositiveIntegerField(default=0)
    absent_count  = models.PositiveIntegerField(default=0)
    late_count    = models.PositiveIntegerField(default=0)
    updated_at    = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['student','subject','month','year']

    def __str__(self):
        return f"{self.student} | {self.subject} | {self.month}/{self.year}"

    @property
    def attendance_percentage(self):
        if self.total_classes == 0:
            return 0
        return round((self.present_count / self.total_classes) * 100, 2)

    @property
    def is_shortage(self):
        return self.attendance_percentage < 75
