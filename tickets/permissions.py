
from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsTicketOwnerOrManager(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
        )

    def has_object_permission(self, request, view, obj):
        user = request.user

        if user.role == 'manager':
            return True

        if obj.author_id != user.id:
            return False

        # Читать собственные тикеты можно всегда.
        if request.method in SAFE_METHODS:
            return True

        # Изменять и удалять можно только тикеты new.
        return obj.status == 'new'


class IsManagerOrReadOnly(BasePermission):

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        if request.method in SAFE_METHODS:
            return True

        return request.user.role == 'manager'


class IsCommentOwnerOrManager(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
        )

    def has_object_permission(self, request, view, obj):
        user = request.user

        if user.role == 'manager':
            return True

        if obj.ticket.author_id != user.id:
            return False

        if request.method in SAFE_METHODS:
            return True

        return obj.author_id == user.id
