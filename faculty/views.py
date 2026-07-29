from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView

from .forms import FacultyForm
from .models import Faculty


class FacultyListView(LoginRequiredMixin, ListView):
    model = Faculty
    template_name = 'faculty/faculty_list.html'
    context_object_name = 'faculty_list'


class FacultyCreateView(LoginRequiredMixin, CreateView):
    model = Faculty
    form_class = FacultyForm
    template_name = 'faculty/faculty_add.html'
    success_url = reverse_lazy('faculty:faculty_list')
