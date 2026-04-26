from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    usertype = models.CharField(max_length=20, choices=[('teacher', 'Teacher'), ('student', 'Student')])

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']

    def __str__(self):
        return self.email 


class UserToken(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tokens')
    token = models.CharField(max_length=255, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expired_at = models.DateTimeField()

    def __str__(self):
        return f"Token for {self.user.email} (Expires: {self.expired_at})"


class TimeSlot(models.Model):
    subject = models.CharField(max_length=100)
    start_time = models.TimeField()
    end_time = models.TimeField()
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, related_name='time_slots')

    class Meta:
        permissions = [
            ("can_edit_timeslot", "Can create/edit/delete TimeSlot"),
            ("can_view_timeslot", "Can view TimeSlot"),
        ]

    def __str__(self):
        return f"{self.subject} ({self.start_time} - {self.end_time})"
