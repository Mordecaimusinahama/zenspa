from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Cycle, DailyLog
from datetime import date
from django.contrib import messages

@login_required
def dashboard(request):
    latest_cycle = Cycle.objects.filter(user=request.user).order_by('-start_date').first()

    # Calculate cycle day if there's an ongoing cycle
    cycle_day = None
    if latest_cycle and latest_cycle.is_ongoing:
        delta = date.today() - latest_cycle.start_date
        cycle_day = delta.days + 1

    context = {
        'latest_cycle': latest_cycle,
        'cycle_day': cycle_day,
        'today': date.today(),
    }
    return render(request, 'tracker/dashboard.html', context)

@login_required
def log_daily(request):
    latest_cycle = Cycle.objects.filter(user=request.user).order_by('-start_date').first()

    if request.method == 'POST':
        flow = request.POST.get('flow')
        mood = request.POST.get('mood')

        # If no cycle exists or user starts a new one (implicitly for now if we had a checkbox)
        # For simplicity, we use the latest cycle or create one if none exists
        if not latest_cycle or not latest_cycle.is_ongoing:
             latest_cycle = Cycle.objects.create(user=request.user, start_date=date.today())

        DailyLog.objects.update_or_create(
            cycle=latest_cycle,
            date=date.today(),
            defaults={
                'flow_intensity': flow,
                'mood': mood
            }
        )

        messages.success(request, "Log updated for today.")
        return redirect('tracker:dashboard')

    return render(request, 'tracker/log_daily.html', {'latest_cycle': latest_cycle})

def resources(request):
    return render(request, 'resources.html')