from django.urls import path
from .views import ResumePageView
app_name = 'resume'
urlpatterns = [path('', ResumePageView.as_view(), name='index')]
