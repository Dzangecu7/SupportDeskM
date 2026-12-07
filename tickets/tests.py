from django.test import TestCase


from django.urls import reverse
from django.contrib.auth import get_user_model

from rest_framework.test import APITestCase
from rest_framework import status

from categories.models import Category
from .models import Ticket, Comment

User = get_user_model()


class TicketAPITests(APITestCase):

    def setUp(self):
        self.user1 = User.objects.create_user(
            username='user1',
            email='user1@test.com',
            password='TestPassword123!'
        )

        self.user2 = User.objects.create_user(
            username='user2',
            email='user2@test.com',
            password='TestPassword123!'
        )

        self.manager = User.objects.create_user(
            username='manager',
            email='manager@test.com',
            password='TestPassword123!',
            role='manager'
        )

        self.category = Category.objects.create(
            name='Technical',
            description='Technical problems'
        )

        self.ticket = Ticket.objects.create(
            title='Login problem',
            description='Cannot login',
            category=self.category,
            author=self.user1
        )

        self.ticket_url = reverse(
            'ticket-detail',
            kwargs={'pk': self.ticket.pk}
        )

    def test_user_sees_only_own_tickets(self):
        self.client.force_authenticate(self.user2)

        response = self.client.get(
            reverse('ticket-list-create')
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 0)

    def test_user_cannot_access_foreign_ticket(self):
        self.client.force_authenticate(self.user2)

        response = self.client.get(self.ticket_url)

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )

    def test_user_can_edit_own_new_ticket(self):
        self.client.force_authenticate(self.user1)

        response = self.client.patch(
            self.ticket_url,
            {'title': 'Updated title'},
            format='json'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.title, 'Updated title')

    def test_user_cannot_edit_open_ticket(self):
        self.ticket.status = Ticket.Status.OPEN
        self.ticket.save()

        self.client.force_authenticate(self.user1)

        response = self.client.patch(
            self.ticket_url,
            {'title': 'Changed title'},
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )

    def test_user_cannot_change_ticket_status(self):
        self.client.force_authenticate(self.user1)

        response = self.client.patch(
            self.ticket_url,
            {'status': 'closed'},
            format='json'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.status, 'new')

    def test_manager_can_change_ticket_status(self):
        self.client.force_authenticate(self.manager)

        response = self.client.patch(
            self.ticket_url,
            {'status': 'open'},
            format='json'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.status, 'open')

    def test_manager_sees_all_tickets(self):
        Ticket.objects.create(
            title='Second ticket',
            description='Another problem',
            category=self.category,
            author=self.user2
        )

        self.client.force_authenticate(self.manager)

        response = self.client.get(
            reverse('ticket-list-create')
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 2)


class CommentAPITests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='commentuser',
            email='commentuser@test.com',
            password='TestPassword123!'
        )

        self.category = Category.objects.create(
            name='General'
        )

        self.ticket = Ticket.objects.create(
            title='Test ticket',
            description='Description',
            category=self.category,
            author=self.user
        )

        self.url = reverse(
            'comment-list-create',
            kwargs={'ticket_pk': self.ticket.pk}
        )

    def test_user_can_create_comment(self):
        self.client.force_authenticate(self.user)

        response = self.client.post(
            self.url,
            {'text': 'Please help me'},
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(Comment.objects.count(), 1)

    def test_comment_author_is_assigned_automatically(self):
        self.client.force_authenticate(self.user)

        response = self.client.post(
            self.url,
            {'text': 'Test comment'},
            format='json'
        )

        self.assertEqual(response.data['author'], 'commentuser')

