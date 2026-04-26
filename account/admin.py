from django.contrib import admin
from .models import User, UserToken, TimeSlot

admin.site.register(User)
admin.site.register(UserToken)
admin.site.register(TimeSlot)