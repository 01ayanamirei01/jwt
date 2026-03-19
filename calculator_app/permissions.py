from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminOrOwnerReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user and request.user.is_staff:
            return True
        return obj.user == request.user and request.method in SAFE_METHODS
