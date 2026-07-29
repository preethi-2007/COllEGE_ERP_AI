from django.db import models
from faculty.models import Faculty, Subject

DAY_CHOICES = [
    (1,'Monday'),(2,'Tuesday'),(3,'Wednesday'),
    (4,'Thursday'),(5,'Friday'),(6,'Saturday'),
]

class Period(models.Model):
    period_number = models.PositiveIntegerField()
    start_time    = models.TimeField()
    end_time      = models.TimeField()
    is_break      = models.BooleanField(default=False)
    label         = models.CharField(max_length=50, blank=True)

    class Meta:
        ordering = ['period_number']

    def __str__(self):
        return f"Period {self.period_number} ({self.start_time} - {self.end_time})"


class Timetable(models.Model):
    department    = models.CharField(max_length=10)
    semester      = models.PositiveIntegerField()
    section       = models.CharField(max_length=5, default='A')
    academic_year = models.CharField(max_length=9)
    day           = models.IntegerField(choices=DAY_CHOICES)
    period        = models.ForeignKey(Period, on_delete=models.CASCADE, related_name='timetable_entries')
    subject       = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='timetable_entries')
    faculty       = models.ForeignKey(Faculty, on_delete=models.SET_NULL, null=True, related_name='timetable_entries')
    room_number   = models.CharField(max_length=20, blank=True)
    is_lab        = models.BooleanField(default=False)
    effective_from= models.DateField()
    effective_to  = models.DateField(null=True, blank=True)

    class Meta:
        unique_together = ['department','semester','section','academic_year','day','period']
        ordering = ['day','period__period_number']

    def __str__(self):
        day_name = dict(DAY_CHOICES).get(self.day,'')
        return f"{self.department} Sem{self.semester} | {day_name} P{self.period.period_number} | {self.subject}"
