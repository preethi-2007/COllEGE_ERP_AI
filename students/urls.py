from django.urls import path
from .views import (
    StudentListView,
    StudentCreateView,
    StudentDetailView,
    StudentUpdateView,
)

app_name = 'students'
urlpatterns = [
    path('', StudentListView.as_view(), name='student_list'),
    path('add/', StudentCreateView.as_view(), name='student_add'),
    path('<str:roll_number>/', StudentDetailView.as_view(), name='student_detail'),
    path('<str:roll_number>/edit/', StudentUpdateView.as_view(), name='student_update'),
]
