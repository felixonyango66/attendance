# health/models.py

from django.db import models
from django.contrib.auth.models import User






class ClientProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.first_name or self.user.username


# Create your models here.
class Appointment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    doctor = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    reason = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return f"{self.user.first_name} - {self.date} {self.time}"


class drug_delivery(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    supplier = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    description = models.TextField()
    date_delivered = models.DateTimeField(auto_now_add=True)
    generic_name = models.TextField()
    drug_ID = models.TextField()

    def __str__(self):

        return f"{self.user.first_name} - {self.date} {self.time}"


