from django.urls import path
from .views import ExamCreateView, ExamListView

app_name = 'exams'
urlpatterns = [
    path('', ExamCreateView.as_view(), name='add_marks'),
    path('result/', ExamListView.as_view(), name='result'),
]
