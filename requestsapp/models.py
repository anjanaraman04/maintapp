from django.db import models

# Create your models here.

class MaintenanceRequest(models.Model):
    PRIORITY_CHOICES = [
        ('High', 'High - Must be done within 24 hours'),
        ('Medium', 'Medium - Within a week'),
        ('Low', 'Low - When you get a chance'),
    ]

    req_date = models.DateField()
    requester = models.CharField(max_length=100)
    room_number = models.CharField(max_length=10)
    description = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES)

    def __str__(self):
        return f"{self.id} - {self.room_number}"