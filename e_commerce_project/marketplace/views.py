from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Farmer, Product, Order, Review, Message
from .serializers import (
    FarmerSerializer,
    ProductSerializer,
    OrderSerializer,
    ReviewSerializer,
    MessageSerializer,
)
from .permissions import (
    IsFarmerProfileOwner,
    IsProductOwner,
    IsOrderOwner,
    IsReviewOwner,
    IsMessageParticipant,
)


class FarmerViewSet(viewsets.ModelViewSet):
    queryset = Farmer.objects.all()
    serializer_class = FarmerSerializer
    permission_classes = [IsAuthenticated, IsFarmerProfileOwner]


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated, IsProductOwner]


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated, IsOrderOwner]

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated, IsReviewOwner]

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)


class MessageViewSet(viewsets.ModelViewSet):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated, IsMessageParticipant]
