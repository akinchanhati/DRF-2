from rest_framework.permissions import BasePermission

class IsTeacherCanEdit(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and 
            request.user.usertype == 'teacher' and 
            request.user.has_perm('account.can_edit_timeslot')
        )

class CanViewTimeSlot(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and 
            request.user.usertype == 'student' and 
            request.user.has_perm('account.can_view_timeslot')
        )