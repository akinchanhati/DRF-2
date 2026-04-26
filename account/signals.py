from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import Permission
from .models import User

# Signal to assign permissions to users based on their usertype
# This signal is triggered after a User instance is saved
@receiver(post_save, sender=User)
def assign_permissions_on_user_creation(sender, instance, created, **kwargs):
    if created:             # Check if the user is newly created
        if instance.usertype == 'teacher':
            perms = ['can_edit_timeslot', 'can_view_timeslot']
        elif instance.usertype == 'student':
            perms = ['can_view_timeslot']
        else:
            perms = []

        for codename in perms:
            try:
                permission = Permission.objects.get(codename=codename)
                instance.user_permissions.add(permission)
            except Permission.DoesNotExist:
                continue
