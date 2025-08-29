from rest_framework import permissions

class IsOrderOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if hasattr(obj, 'order'):
            return obj.order.client == request.user or request.user.is_admin
        return obj.client == request.user or request.user.is_admin
