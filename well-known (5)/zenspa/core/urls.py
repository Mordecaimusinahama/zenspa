from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('features/', views.features, name='features'),
    path('explore/', views.explore, name='explore'),
    path('learn/', views.learn, name='learn'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]
