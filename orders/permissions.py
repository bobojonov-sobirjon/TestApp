from rest_framework import permissions

class IsOwnerOrWorker(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.client == request.user or obj.worker == request.user or request.user.is_admin

class IsWorkerOrAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_worker or request.user.is_admin
    
    def has_object_permission(self, request, view, obj):
        return obj.worker == request.user or request.user.is_admin
