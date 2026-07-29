from django.contrib import admin
from .models import AttendanceSession, Attendance, AttendanceSummary

@admin.register(AttendanceSession)
class AttendanceSessionAdmin(admin.ModelAdmin):
    list_display  = ['subject','faculty','date','department','semester']
    list_filter   = ['department','semester','date']
    search_fields = ['subject__subject_name']

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['student','session','status']
    list_filter  = ['status','session__date']

@admin.register(AttendanceSummary)
class AttendanceSummaryAdmin(admin.ModelAdmin):
    list_display = ['student','subject','month','year','attendance_percentage','is_shortage']
    list_filter  = ['month','year']
