from django.db import models
from students.models import Student
from faculty.models import Subject


EXAM_TYPE_CHOICES = [
    ('internal1', 'Internal Assessment 1'),
    ('internal2', 'Internal Assessment 2'),
    ('midterm', 'Midterm Exam'),
    ('final', 'Final Exam'),
    ('practical', 'Practical Exam'),
    ('viva', 'Viva Voce'),
    ('assignment', 'Assignment'),
]

GRADE_CHOICES = [
    ('O',  'Outstanding (91-100)'),
    ('A+', 'Excellent (81-90)'),
    ('A',  'Very Good (71-80)'),
    ('B+', 'Good (61-70)'),
    ('B',  'Above Average (51-60)'),
    ('C',  'Average (41-50)'),
    ('F',  'Fail (below 40)'),
    ('AB', 'Absent'),
]


class Exam(models.Model):
    title = models.CharField(max_length=200)
    exam_type = models.CharField(max_length=20, choices=EXAM_TYPE_CHOICES)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='exams')
    department = models.CharField(max_length=10)
    semester = models.PositiveIntegerField()
    exam_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    total_marks = models.PositiveIntegerField(default=100)
    passing_marks = models.PositiveIntegerField(default=40)
    hall_number = models.CharField(max_length=50, blank=True)
    instructions = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-exam_date']

    def __str__(self):
        return f"{self.title} | {self.subject} | {self.exam_date}"


class Result(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='results')
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='results')
    marks_obtained = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    grade = models.CharField(max_length=2, choices=GRADE_CHOICES, blank=True)
    is_absent = models.BooleanField(default=False)
    remarks = models.CharField(max_length=300, blank=True)
    verified_by = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['exam', 'student']
        ordering = ['exam', 'student']

    def __str__(self):
        return f"{self.student} | {self.exam} | {self.marks_obtained}"

    def save(self, *args, **kwargs):
        """Auto-calculate grade from marks before saving."""
        if self.is_absent:
            self.grade = 'AB'
        elif self.marks_obtained is not None:
            pct = float(self.marks_obtained) / self.exam.total_marks * 100
            if pct >= 91:   self.grade = 'O'
            elif pct >= 81: self.grade = 'A+'
            elif pct >= 71: self.grade = 'A'
            elif pct >= 61: self.grade = 'B+'
            elif pct >= 51: self.grade = 'B'
            elif pct >= 41: self.grade = 'C'
            else:           self.grade = 'F'
        super().save(*args, **kwargs)

    @property
    def percentage(self):
        if self.marks_obtained is None:
            return None
        return round(float(self.marks_obtained) / self.exam.total_marks * 100, 2)

    @property
    def is_passed(self):
        if self.is_absent or self.marks_obtained is None:
            return False
        return self.marks_obtained >= self.exam.passing_marks


class HallTicket(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='hall_tickets')
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='hall_tickets')
    ticket_number = models.CharField(max_length=30, unique=True)
    seat_number = models.CharField(max_length=10, blank=True)
    issued_on = models.DateField(auto_now_add=True)
    is_valid = models.BooleanField(default=True)

    class Meta:
        unique_together = ['exam', 'student']

    def __str__(self):
        return f"HT-{self.ticket_number} | {self.student} | {self.exam}"