from rest_framework import permissions

class IsActiveEmployee(permissions.BasePermission):
    """Разрешение доступа только для активных сотрудников"""

    message = "Доступ разрешён только активным сотрудникам."

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        return (request.user.is_active and request.user.is_employee)

    def has_object_permission(self, request, view, obj):
        return self.has_permission(request, view)