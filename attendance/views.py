from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView

from .forms import AttendanceSessionForm
from .models import AttendanceSession


class AttendanceSessionListView(LoginRequiredMixin, ListView):
    model = AttendanceSession
    template_name = 'attendance/attendance_report.html'
    context_object_name = 'sessions'


class AttendanceSessionCreateView(LoginRequiredMixin, CreateView):
    model = AttendanceSession
    form_class = AttendanceSessionForm
    template_name = 'attendance/mark_attendance.html'
    success_url = reverse_lazy('attendance:attendance_report')
