from django.db import models
from django.contrib.auth.models import User

class Cycle(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cycles')
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    is_ongoing = models.BooleanField(default=True)

    def __str__(self):
        return f"Cycle starting {self.start_date} for {self.user.username}"

class DailyLog(models.Model):
    FLOW_CHOICES = [
        ('none', 'No Flow'),
        ('light', 'Light'),
        ('medium', 'Medium'),
        ('heavy', 'Heavy'),
    ]

    cycle = models.ForeignKey(Cycle, on_delete=models.CASCADE, related_name='logs')
    date = models.DateField()
    flow_intensity = models.CharField(max_length=10, choices=FLOW_CHOICES, default='none')
    mood = models.CharField(max_length=100, blank=True)
    symptoms = models.TextField(blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        unique_together = ('cycle', 'date')

    def __str__(self):
        return f"Log for {self.date} - {self.cycle.user.username}"