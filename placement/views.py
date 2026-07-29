from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView

from .forms import PlacementDriveForm
from .models import PlacementDrive


class PlacementDriveListView(LoginRequiredMixin, ListView):
    model = PlacementDrive
    template_name = 'placement/prediction_result.html'
    context_object_name = 'placement_drives'


class PlacementDriveCreateView(LoginRequiredMixin, CreateView):
    model = PlacementDrive
    form_class = PlacementDriveForm
    template_name = 'placement/predict.html'
    success_url = reverse_lazy('placement:prediction_result')
