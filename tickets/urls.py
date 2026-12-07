
from django.urls import path

from .views import (
    TicketListCreateView,
    TicketDetailView,
    CommentListCreateView,
    CommentDetailView
)

urlpatterns = [
    path(
        '',
        TicketListCreateView.as_view(),
        name='ticket-list-create'
    ),

    path(
        '<int:pk>/',
        TicketDetailView.as_view(),
        name='ticket-detail'
    ),

    path(
        '<int:ticket_pk>/comments/',
        CommentListCreateView.as_view(),
        name='comment-list-create'
    ),

    path(
        '<int:ticket_pk>/comments/<int:pk>/',
        CommentDetailView.as_view(),
        name='comment-detail'
    ),
]
