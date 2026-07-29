from django.db import models
from students.models import Student


FEE_TYPE_CHOICES = [
    ('tuition', 'Tuition Fee'),
    ('exam', 'Examination Fee'),
    ('library', 'Library Fee'),
    ('lab', 'Laboratory Fee'),
    ('hostel', 'Hostel Fee'),
    ('transport', 'Transport Fee'),
    ('sports', 'Sports Fee'),
    ('misc', 'Miscellaneous'),
]

PAYMENT_MODE_CHOICES = [
    ('cash', 'Cash'),
    ('upi', 'UPI'),
    ('netbanking', 'Net Banking'),
    ('card', 'Debit/Credit Card'),
    ('dd', 'Demand Draft'),
    ('cheque', 'Cheque'),
]

PAYMENT_STATUS_CHOICES = [
    ('pending', 'Pending'),
    ('paid', 'Paid'),
    ('partial', 'Partially Paid'),
    ('overdue', 'Overdue'),
    ('waived', 'Waived'),
]


class FeeStructure(models.Model):
    """Fee amounts defined per year/department/semester."""
    academic_year = models.CharField(max_length=9)  # e.g. "2024-2025"
    department = models.CharField(max_length=10)
    semester = models.PositiveIntegerField()
    fee_type = models.CharField(max_length=20, choices=FEE_TYPE_CHOICES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    due_date = models.DateField()
    late_fine_per_day = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ['academic_year', 'department', 'semester', 'fee_type']
        ordering = ['academic_year', 'department', 'semester']

    def __str__(self):
        return f"{self.fee_type} | {self.department} Sem {self.semester} | {self.academic_year}"


class FeeRecord(models.Model):
    """Individual fee record assigned to a student."""
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='fee_records')
    fee_structure = models.ForeignKey(FeeStructure, on_delete=models.PROTECT, related_name='records')
    amount_due = models.DecimalField(max_digits=10, decimal_places=2)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    late_fine = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    status = models.CharField(max_length=10, choices=PAYMENT_STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.student} | {self.fee_structure.fee_type} | {self.status}"

    @property
    def balance_due(self):
        return self.amount_due + self.late_fine - self.amount_paid

    def update_status(self):
        if self.amount_paid == 0:
            self.status = 'pending'
        elif self.amount_paid >= self.amount_due + self.late_fine:
            self.status = 'paid'
        else:
            self.status = 'partial'


class Payment(models.Model):
    """Each transaction made against a FeeRecord."""
    fee_record = models.ForeignKey(FeeRecord, on_delete=models.CASCADE, related_name='payments')
    receipt_number = models.CharField(max_length=30, unique=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_mode = models.CharField(max_length=15, choices=PAYMENT_MODE_CHOICES)
    transaction_id = models.CharField(max_length=100, blank=True)
    payment_date = models.DateField()
    collected_by = models.CharField(max_length=100)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-payment_date']

    def __str__(self):
        return f"Receipt {self.receipt_number} | ₹{self.amount} | {self.payment_date}"