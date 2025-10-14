from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import FarmerViewSet, ProductViewSet, OrderViewSet, ReviewViewSet, MessageViewSet

router = DefaultRouter()
router.register(r'farmers', FarmerViewSet)
router.register(r'products', ProductViewSet)
router.register(r'orders', OrderViewSet)
router.register(r'reviews', ReviewViewSet)
router.register(r'messages', MessageViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
