from django.contrib.auth.models import User
from rest_framework import routers, serializers, viewsets
from .models import Customer

# Serializer converts complex Python Model instance/object into Python native form so that it can be presented via API
# class CustomerSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Customer
#         fields = ('id','name','address','department','document','created_at')

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ('id','name','address','created_at')