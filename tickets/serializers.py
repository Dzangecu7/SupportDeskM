
from rest_framework import serializers
from .models import Ticket, Comment


class TicketSerializer(serializers.ModelSerializer):

    author = serializers.ReadOnlyField(
        source='author.username'
    )

    category_name = serializers.ReadOnlyField(
        source='category.name'
    )

    class Meta:
        model = Ticket
        fields = [
            'id',
            'title',
            'description',
            'category',
            'category_name',
            'author',
            'status',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'author',
            'created_at',
            'updated_at',
        ]

    def get_fields(self):
        fields = super().get_fields()
        request = self.context.get('request')

        if (
            not request
            or not request.user.is_authenticated
            or request.user.role != 'manager'
        ):
            fields['status'].read_only = True

        return fields


class CommentSerializer(serializers.ModelSerializer):

    author = serializers.ReadOnlyField(
        source='author.username'
    )

    class Meta:
        model = Comment
        fields = [
            'id',
            'ticket',
            'author',
            'text',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'ticket',
            'author',
            'created_at',
        ]
