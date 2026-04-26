from django.urls import path
from .views import RegisterAPIView, LoginAPIView, UserAPIView, RefreshAPIView, LogoutAPIView
from .views import TimeSlotCreateAPI, TimeSlotListView, UserPermissionsView

urlpatterns = [
    path('register/', RegisterAPIView.as_view()),
    path('login/', LoginAPIView.as_view()),
    path('user/', UserAPIView.as_view()),
    path('refresh/', RefreshAPIView.as_view()),
    path('logout/', LogoutAPIView.as_view()),


    # This endpoint is meant for Teacher can create/edit/delete TimeSlot
    path('timeslot/create/', TimeSlotCreateAPI.as_view(), name='timeslot_create'),

    # This endpoint is meant for Student that will return the list of all time slots
    path('timeslot/list/', TimeSlotListView.as_view(), name='timeslot_list'),

    # This endpoint will return the permissions of the signed in user
    path('user/permissions/', UserPermissionsView.as_view(), name='user-permissions'),

]