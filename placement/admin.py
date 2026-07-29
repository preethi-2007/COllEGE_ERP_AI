from django.contrib import admin
from .models import Company, PlacementDrive, PlacementApplication, PlacementRecord

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display  = ['name','industry','contact_person','contact_email']
    search_fields = ['name','industry']

@admin.register(PlacementDrive)
class PlacementDriveAdmin(admin.ModelAdmin):
    list_display = ['company','job_title','package_lpa','drive_date','status']
    list_filter  = ['status','drive_date']

@admin.register(PlacementApplication)
class PlacementApplicationAdmin(admin.ModelAdmin):
    list_display  = ['student','drive','status','applied_on']
    list_filter   = ['status']
    search_fields = ['student__roll_number','student__first_name']

@admin.register(PlacementRecord)
class PlacementRecordAdmin(admin.ModelAdmin):
    list_display = ['student','company','job_title','package_lpa','offer_date']
    list_filter  = ['company','offer_date']
