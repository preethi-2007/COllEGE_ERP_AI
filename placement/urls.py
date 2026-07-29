from django.urls import path
from .views import PlacementDriveCreateView, PlacementDriveListView

app_name = 'placement'
urlpatterns = [
    path('', PlacementDriveCreateView.as_view(), name='predict'),
    path('result/', PlacementDriveListView.as_view(), name='prediction_result'),
]
