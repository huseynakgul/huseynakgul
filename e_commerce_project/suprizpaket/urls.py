from django.urls import path
from . import views

urlpatterns = [
    path('', views.get_available_packages, name='get_available_packages'),
    path('order/', views.create_order, name='create_order'),
]
