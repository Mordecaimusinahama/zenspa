from django.urls import path
from . import views

app_name = 'tracker'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('log/', views.log_daily, name='log_daily'),
    path('resources/', views.resources, name='resources'),
]