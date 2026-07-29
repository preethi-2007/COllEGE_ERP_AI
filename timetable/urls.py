from django.urls import path
from .views import TimetableCreateView, TimetableListView

app_name = 'timetable'
urlpatterns = [
    path('', TimetableCreateView.as_view(), name='timetable'),
    path('list/', TimetableListView.as_view(), name='timetable_list'),
]
