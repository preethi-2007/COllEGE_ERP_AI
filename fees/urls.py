from django.urls import path
from .views import FeeStructureCreateView, FeeStructureListView

app_name = 'fees'
urlpatterns = [
    path('', FeeStructureCreateView.as_view(), name='fee_status'),
    path('list/', FeeStructureListView.as_view(), name='fee_list'),
]
