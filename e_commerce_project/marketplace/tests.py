from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Farmer, Product, Order, Review

class MarketplaceAPITests(APITestCase):
    def setUp(self):
        # Create users
        self.farmer_user = User.objects.create_user(username='farmer', password='password123')
        self.customer_user = User.objects.create_user(username='customer', password='password123')

        # Create Farmer profile
        self.farmer = Farmer.objects.create(user=self.farmer_user, farm_name='Test Farm')

        # Create a Product
        self.product = Product.objects.create(
            farmer=self.farmer,
            name='Test Product',
            price=10.00,
            stock=100
        )

    def test_unauthenticated_access_denied(self):
        """
        Ensure unauthenticated users cannot access any endpoint.
        """
        response = self.client.get('/api/marketplace/products/')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_product_list_access(self):
        """
        Ensure authenticated users can list products.
        """
        self.client.login(username='customer', password='password123')
        response = self.client.get('/api/marketplace/products/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_product_owner_can_update(self):
        """
        Ensure the farmer who owns the product can update it.
        """
        self.client.login(username='farmer', password='password123')
        update_data = {'name': 'Updated Product Name'}
        response = self.client.patch(f'/api/marketplace/products/{self.product.id}/', update_data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Updated Product Name')

    def test_other_user_cannot_update_product(self):
        """
        Ensure a user who does not own the product cannot update it.
        """
        self.client.login(username='customer', password='password123')
        update_data = {'name': 'Malicious Update'}
        response = self.client.patch(f'/api/marketplace/products/{self.product.id}/', update_data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_customer_can_create_order(self):
        """
        Ensure a customer can create an order.
        """
        self.client.login(username='customer', password='password123')
        order_data = {
            'delivery_method': 'PICKUP',
        }
        response = self.client.post('/api/marketplace/orders/', order_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Order.objects.count(), 1)
        self.assertEqual(Order.objects.first().customer, self.customer_user)

    def test_order_owner_can_view_order(self):
        """
        Ensure a customer can view their own order.
        """
        self.client.login(username='customer', password='password123')
        order = Order.objects.create(customer=self.customer_user, delivery_method='PICKUP')
        response = self.client.get(f'/api/marketplace/orders/{order.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_other_user_cannot_view_order(self):
        """
        Ensure a user cannot view an order they do not own.
        """
        order = Order.objects.create(customer=self.customer_user, delivery_method='PICKUP')
        # Log in as the farmer, not the customer
        self.client.login(username='farmer', password='password123')
        response = self.client.get(f'/api/marketplace/orders/{order.id}/')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_customer_can_create_review(self):
        """
        Ensure a customer can create a review.
        """
        self.client.login(username='customer', password='password123')
        review_data = {
            'product': self.product.id,
            'product_rating': 5,
            'farmer_rating': 4,
            'comment': 'Great product!'
        }
        response = self.client.post(f'/api/marketplace/reviews/', review_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Review.objects.count(), 1)
        self.assertEqual(Review.objects.first().customer, self.customer_user)

    def test_review_owner_can_update_review(self):
        """
        Ensure a customer can update their own review.
        """
        review = Review.objects.create(
            product=self.product,
            customer=self.customer_user,
            product_rating=4,
            farmer_rating=4,
            comment='Initial comment.'
        )
        self.client.login(username='customer', password='password123')
        update_data = {'comment': 'Updated comment.'}
        response = self.client.patch(f'/api/marketplace/reviews/{review.id}/', update_data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['comment'], 'Updated comment.')

    def test_other_user_cannot_update_review(self):
        """
        Ensure another user cannot update someone else's review.
        """
        review = Review.objects.create(
            product=self.product,
            customer=self.customer_user,
            product_rating=4,
            farmer_rating=4,
            comment='Initial comment.'
        )
        # Log in as the farmer
        self.client.login(username='farmer', password='password123')
        update_data = {'comment': 'Malicious update.'}
        response = self.client.patch(f'/api/marketplace/reviews/{review.id}/', update_data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
