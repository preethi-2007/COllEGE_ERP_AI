from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from .views import SignUpView

urlpatterns = [
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(template_name='logged_out.html'), name='logout'),
    path('signup/', SignUpView.as_view(), name='signup'),
    path('dashboard/', login_required(TemplateView.as_view(template_name='dashboard.html')), name='dashboard'),
    path('admin/', admin.site.urls),
    path('students/',    include('students.urls',    namespace='students')),
    path('faculty/',     include('faculty.urls',     namespace='faculty')),
    path('attendance/',  include('attendance.urls',  namespace='attendance')),
    path('exams/',       include('exams.urls',       namespace='exams')),
    path('fees/',        include('fees.urls',        namespace='fees')),
    path('timetable/',   include('timetable.urls',   namespace='timetable')),
    path('placement/',   include('placement.urls',   namespace='placement')),
    path('ai/',          include('ai_assistant.urls',namespace='ai_assistant')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
