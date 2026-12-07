
from django.shortcuts import get_object_or_404

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from drf_spectacular.utils import extend_schema, OpenApiParameter

from .models import Ticket, Comment
from .serializers import TicketSerializer, CommentSerializer
from .permissions import (
    IsTicketOwnerOrManager,
    IsCommentOwnerOrManager
)

@extend_schema(
    parameters=[
        OpenApiParameter(
            name='status',
            description='Filter by ticket status: new, open, closed',
            required=False,
            type=str
        ),
        OpenApiParameter(
            name='category',
            description='Filter by category ID',
            required=False,
            type=int
        ),
        OpenApiParameter(
            name='search',
            description='Search tickets by title',
            required=False,
            type=str
        ),
        OpenApiParameter(
            name='ordering',
            description='Sort by created_at, -created_at, updated_at, -updated_at, title, -title',
            required=False,
            type=str
        ),
    ]
)


class TicketListCreateView(generics.ListCreateAPIView):

    serializer_class = TicketSerializer
    permission_classes = [
        IsAuthenticated,
        IsTicketOwnerOrManager
    ]

    def get_queryset(self):
        user = self.request.user

        queryset = Ticket.objects.select_related(
            'author',
            'category'
        )

        if user.role != 'manager':
            queryset = queryset.filter(author=user)

        status = self.request.query_params.get('status')
        category = self.request.query_params.get('category')
        search = self.request.query_params.get('search')
        ordering = self.request.query_params.get(
            'ordering', '-created_at'
        )

        if status:
            queryset = queryset.filter(status=status)

        if category:
            queryset = queryset.filter(category_id=category)

        if search:
            queryset = queryset.filter(title__icontains=search)

        allowed_ordering = [
            'created_at',
            '-created_at',
            'updated_at',
            '-updated_at',
            'title',
            '-title',
        ]

        if ordering in allowed_ordering:
            queryset = queryset.order_by(ordering)

        return queryset

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class TicketDetailView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = TicketSerializer
    permission_classes = [
        IsAuthenticated,
        IsTicketOwnerOrManager
    ]

    def get_queryset(self):
        user = self.request.user

        queryset = Ticket.objects.select_related(
            'author',
            'category'
        )

        if user.role != 'manager':
            queryset = queryset.filter(author=user)

        return queryset


class CommentListCreateView(generics.ListCreateAPIView):

    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated]

    def get_ticket(self):
        user = self.request.user

        queryset = Ticket.objects.all()

        if user.role != 'manager':
            queryset = queryset.filter(author=user)

        return get_object_or_404(
            queryset,
            pk=self.kwargs['ticket_pk']
        )

    def get_queryset(self):
        ticket = self.get_ticket()

        return Comment.objects.filter(
            ticket=ticket
        ).select_related('author', 'ticket')

    def perform_create(self, serializer):
        serializer.save(
            ticket=self.get_ticket(),
            author=self.request.user
        )


class CommentDetailView(generics.RetrieveUpdateDestroyAPIView):

    serializer_class = CommentSerializer
    permission_classes = [
        IsAuthenticated,
        IsCommentOwnerOrManager
    ]

    def get_queryset(self):
        user = self.request.user

        queryset = Comment.objects.filter(
            ticket_id=self.kwargs['ticket_pk']
        ).select_related('author', 'ticket')

        if user.role != 'manager':
            queryset = queryset.filter(
                ticket__author=user
            )

        return queryset

