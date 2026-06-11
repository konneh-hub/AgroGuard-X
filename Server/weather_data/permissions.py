from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsFarmOwnerOrReadOnly(BasePermission):
    """
    Permission to check if user is the owner of the farm.
    Safe methods (GET, HEAD, OPTIONS) are allowed for any authenticated user.
    Write operations are allowed only to farm owners.
    """
    
    def has_permission(self, request, view):
        # Allow any authenticated user to read
        if request.method in SAFE_METHODS:
            return request.user and request.user.is_authenticated
        # Require authentication for write operations
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        # Allow any authenticated user to read
        if request.method in SAFE_METHODS:
            return True
        # Check if user owns the farm
        return obj.farm.owner == request.user


class IsAuthenticatedAndFarmOwner(BasePermission):
    """
    Permission to check if user is authenticated and owns the farm.
    All operations require both authentication and farm ownership.
    """
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        return obj.farm.owner == request.user
