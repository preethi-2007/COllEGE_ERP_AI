from django.contrib import admin
from .models import Period, Timetable

@admin.register(Period)
class PeriodAdmin(admin.ModelAdmin):
    list_display = ['period_number','start_time','end_time','is_break','label']

@admin.register(Timetable)
class TimetableAdmin(admin.ModelAdmin):
    list_display  = ['department','semester','section','day','period','subject','faculty','room_number']
    list_filter   = ['department','semester','section','day','academic_year']
