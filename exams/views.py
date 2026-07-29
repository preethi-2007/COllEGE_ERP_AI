from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView

from .forms import ExamForm
from .models import Exam


class ExamListView(LoginRequiredMixin, ListView):
    model = Exam
    template_name = 'exams/result.html'
    context_object_name = 'exams'


class ExamCreateView(LoginRequiredMixin, CreateView):
    model = Exam
    form_class = ExamForm
    template_name = 'exams/add_marks.html'
    success_url = reverse_lazy('exams:result')
