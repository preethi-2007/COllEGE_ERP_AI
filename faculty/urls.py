from django.urls import path
from .views import FacultyListView, FacultyCreateView

app_name = 'faculty'
urlpatterns = [
    path('', FacultyListView.as_view(), name='faculty_list'),
    path('add/', FacultyCreateView.as_view(), name='faculty_add'),
]
