from django.db import models
from django.contrib.auth.models import User



class Event(models.Model):
    name = models.CharField(max_length =    200)
    description = models.TextField()
    location = models.CharField(max_length = 100)
    date = models.DateTimeField()
    total_tickets = models.PositiveIntegerField(default=50)
    available_tickets = models.PositiveIntegerField(default=50)

    def __str__(self):
        return self.name
    




class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    booked_at = models.DateTimeField(auto_now_add=True)
    tickets = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.user.username} - {self.event.name}"
