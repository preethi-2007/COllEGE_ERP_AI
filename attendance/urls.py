from django.urls import path
from .views import AttendanceSessionCreateView, AttendanceSessionListView

app_name = 'attendance'
urlpatterns = [
    path('', AttendanceSessionCreateView.as_view(), name='mark_attendance'),
    path('report/', AttendanceSessionListView.as_view(), name='attendance_report'),
]
