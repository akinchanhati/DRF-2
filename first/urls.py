from django.contrib import admin
from django.urls import path, include
from first import views
from rest_framework import routers
# from core.views import CustomerViewSet
# from core.views import CustomerViewSet, DepartmentViewSet

# Routers provide an easy way of automatically determining the URL conf.
# router = routers.SimpleRouter()
# router.register(r'customers', CustomerViewSet, basename='customer')
# router.register(r'department', DepartmentViewSet, basename='department')
# from core import views

urlpatterns = [
    # path('api/', include(router.urls)),
    path('api/',include("account.urls")),
    path('customer/',include("core.urls")),
    # path('', views.userInput),
    path('admin/', admin.site.urls),
    # path('api-auth/', include('rest_framework.urls')),

    
]
