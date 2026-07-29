from django.contrib import admin
from .models import Faculty, Subject

@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display  = ['faculty_id','first_name','last_name','department','designation','is_active']
    list_filter   = ['department','designation','is_active']
    search_fields = ['faculty_id','first_name','last_name','email']

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display  = ['subject_code','subject_name','department','semester','credits','faculty']
    list_filter   = ['department','semester','is_lab']
    search_fields = ['subject_code','subject_name']
