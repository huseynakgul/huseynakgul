from rest_framework import permissions


class IsFarmerProfileOwner(permissions.BasePermission):
    """
    Custom permission to only allow owner of a farmer profile to edit it.
    """
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.user == request.user


class IsProductOwner(permissions.BasePermission):
    """
    Custom permission to only allow owner of a product to edit it.
    """
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.farmer.user == request.user


class IsOrderOwner(permissions.BasePermission):
    """
    Custom permission to only allow owner of an order to view/edit it.
    """
    def has_object_permission(self, request, view, obj):
        return obj.customer == request.user


class IsReviewOwner(permissions.BasePermission):
    """
    Custom permission to only allow owner of a review to edit it.
    """
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.customer == request.user


class IsMessageParticipant(permissions.BasePermission):
    """
    Custom permission to only allow sender or receiver to see the message.
    """
    def has_object_permission(self, request, view, obj):
        return obj.sender == request.user or obj.receiver == request.user
