from rest_framework import permissions

class IsSuperAdmin(permissions.BasePermission):
    """
    Allows access only to super admin users.
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == 'Super Admin')


class IsDoctor(permissions.BasePermission):
    """
    Allows access only to doctor users.
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == 'Doctor')


class IsReceptionist(permissions.BasePermission):
    """
    Allows access only to receptionist users.
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == 'Receptionist')


class IsLabTechnician(permissions.BasePermission):
    """
    Allows access only to lab technician users.
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == 'Lab Technician')


class IsPharmacist(permissions.BasePermission):
    """
    Allows access only to pharmacist users.
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == 'Pharmacist')


class IsAccountant(permissions.BasePermission):
    """
    Allows access only to accountant users.
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.role == 'Accountant')
