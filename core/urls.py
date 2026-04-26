from django.urls import path

from core import views

urlpatterns = [
    # path('register/', views.home, name="register"),
    path('register_api/', views.register_customer, name="register_api"),
    # path('list/',views.customer_list, name='customer_list'),
    path('list_api/',views.list_api, name='list_api'),
    # path('update_patch_api/<int:pk>/', views.update_patch_api, name='update_api'),
    # path('update_put_api/', views.update_put_api, name='update_put_api'),
    # path('delete_api/', views.delete_api, name='delete_api'),
]