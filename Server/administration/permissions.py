from rest_framework import permissions


class IsAdminRole(permissions.BasePermission):
    """Allow access only to admin users (is_staff or role == 'admin')."""

    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        return bool(user.is_staff or getattr(user, 'role', None) == 'admin')
