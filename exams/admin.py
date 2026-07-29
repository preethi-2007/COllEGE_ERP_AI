from django.contrib import admin
from .models import Exam, Result, HallTicket

@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display  = ['title','subject','exam_type','exam_date','total_marks']
    list_filter   = ['exam_type','department','semester']
    search_fields = ['title','subject__subject_name']

@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display  = ['student','exam','marks_obtained','grade','is_passed']
    list_filter   = ['grade','is_absent','exam__exam_type']
    search_fields = ['student__roll_number','student__first_name']

@admin.register(HallTicket)
class HallTicketAdmin(admin.ModelAdmin):
    list_display  = ['ticket_number','student','exam','seat_number','is_valid']
    search_fields = ['ticket_number','student__roll_number']
