from django.contrib import admin
from .models import FeeStructure, FeeRecord, Payment

@admin.register(FeeStructure)
class FeeStructureAdmin(admin.ModelAdmin):
    list_display  = ['fee_type','department','semester','academic_year','amount','due_date']
    list_filter   = ['fee_type','department','academic_year']

@admin.register(FeeRecord)
class FeeRecordAdmin(admin.ModelAdmin):
    list_display  = ['student','fee_structure','amount_due','amount_paid','status']
    list_filter   = ['status','fee_structure__fee_type']
    search_fields = ['student__roll_number','student__first_name']

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display  = ['receipt_number','fee_record','amount','payment_mode','payment_date']
    list_filter   = ['payment_mode','payment_date']
    search_fields = ['receipt_number','transaction_id']
