from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView

from .forms import TimetableForm
from .models import Timetable


class TimetableListView(LoginRequiredMixin, ListView):
    model = Timetable
    template_name = 'timetable/timetable.html'
    context_object_name = 'timetable_entries'


class TimetableCreateView(LoginRequiredMixin, CreateView):
    model = Timetable
    form_class = TimetableForm
    template_name = 'timetable/timetable.html'
    success_url = reverse_lazy('timetable:timetable')
