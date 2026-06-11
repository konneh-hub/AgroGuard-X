from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsFarmOwnerOrReadOnly(BasePermission):
    """
    Permission to check if user is the farm owner.
    - SAFE_METHODS (GET, HEAD, OPTIONS) allowed for all authenticated users
    - Write operations only allowed if user owns the farm
    """

    def has_object_permission(self, request, view, obj):
        # Read permissions allowed to authenticated users who own the farm
        if request.method in SAFE_METHODS:
            return obj.farm.owner == request.user

        # Write permissions only for farm owner
        return obj.farm.owner == request.user


class IsAuthenticatedAndFarmOwner(BasePermission):
    """
    Custom permission to ensure only authenticated users who own a farm
    can create diagnoses for that farm.
    """

    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        return obj.farm.owner == request.user
