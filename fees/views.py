from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView

from .forms import FeeStructureForm
from .models import FeeStructure


class FeeStructureListView(LoginRequiredMixin, ListView):
    model = FeeStructure
    template_name = 'fees/fee_status.html'
    context_object_name = 'fees'


class FeeStructureCreateView(LoginRequiredMixin, CreateView):
    model = FeeStructure
    form_class = FeeStructureForm
    template_name = 'fees/fee_status.html'
    success_url = reverse_lazy('fees:fee_status')
