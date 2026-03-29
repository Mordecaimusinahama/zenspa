from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages

def home(request):
    return render(request, 'index.html')

def features(request):
    return render(request, 'features.html')

def explore(request):
    return render(request, 'explore.html')

def learn(request):
    return render(request, 'learn.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')
