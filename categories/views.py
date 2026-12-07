
from rest_framework.generics import ListCreateAPIView
from rest_framework.permissions import IsAuthenticated

from .models import Category
from .serializers import CategorySerializer
from tickets.permissions import IsManagerOrReadOnly


class CategoryListView(ListCreateAPIView):

    queryset = Category.objects.all().order_by('name')
    serializer_class = CategorySerializer

    permission_classes = [
        IsAuthenticated,
        IsManagerOrReadOnly
    ]

