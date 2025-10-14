from unittest.mock import patch, MagicMock
from django.test import TestCase, override_settings
from django.db.models.signals import post_save
import requests

from .models import Customer, Order, OrderItem
from .services import create_invoice_for_order
from .signals import order_post_save


class InvoiceServiceTestCase(TestCase):
    def setUp(self):
        """Set up the necessary objects for testing."""
        self.customer = Customer.objects.create(
            name="Test Customer", tax_id="1234567890"
        )
        self.order = Order.objects.create(
            customer=self.customer,
            status="PENDING",
            shipping_fee=15.00,
            order_reference="ORDER-TEST-123",
        )
        self.order_item = OrderItem.objects.create(
            order=self.order,
            product_name="Test Product",
            quantity=2,
            unit_price=100.00,
            vat_rate=18,
        )

    @patch("orders.services.requests.post")
    @override_settings(HIZLIFATURA_API_KEY="test_api_key")
    def test_create_invoice_successfully(self, mock_post):
        """
        Test that an invoice is created successfully when the API call is successful.
        """
        # Mock the API response
        mock_response = MagicMock()
        mock_response.status_code = 201
        mock_response.json.return_value = {
            "invoice_url": "http://example.com/invoice/123"
        }
        mock_post.return_value = mock_response

        # Call the service function
        create_invoice_for_order(self.order.id)

        # Refresh the order from the database
        self.order.refresh_from_db()

        # Assert that the API was called with the correct data
        mock_post.assert_called_once()
        expected_url = "https://api.hizlifatura.com/v1/invoices"
        expected_headers = {
            "X-API-KEY": "test_api_key",
            "Content-Type": "application/json",
        }
        self.assertEqual(mock_post.call_args[0][0], expected_url)
        self.assertEqual(mock_post.call_args[1]["headers"], expected_headers)

        # Assert that the invoice_url was saved
        self.assertEqual(self.order.invoice_url, "http://example.com/invoice/123")

    @patch("orders.services.requests.post")
    @override_settings(HIZLIFATURA_API_KEY="test_api_key")
    def test_create_invoice_api_error(self, mock_post):
        """
        Test that an exception is raised when the API call fails.
        """
        # Mock a failed API response
        mock_post.side_effect = requests.exceptions.HTTPError("API Error")

        # Assert that the function raises an exception
        with self.assertRaises(requests.exceptions.HTTPError):
            create_invoice_for_order(self.order.id)

        # Refresh the order and check that the invoice_url is not set
        self.order.refresh_from_db()
        self.assertIsNone(self.order.invoice_url)

    def test_create_invoice_for_nonexistent_order(self):
        """
        Test that an exception is raised when the order does not exist.
        """
        with self.assertRaises(Order.DoesNotExist):
            create_invoice_for_order(9999) # An ID that does not exist


class OrderSignalTestCase(TestCase):
    def setUp(self):
        """Set up the necessary objects for testing."""
        self.customer = Customer.objects.create(
            name="Signal Customer", tax_id="0987654321"
        )
        self.order = Order.objects.create(
            customer=self.customer,
            status="PENDING",
            shipping_fee=20.00,
            order_reference="ORDER-SIGNAL-456",
        )

    @patch("orders.signals.create_invoice_for_order")
    def test_invoice_creation_triggered_on_status_shipped(self, mock_create_invoice):
        """
        Test that the invoice creation service is called when an order's status
        is changed to 'SHIPPED'.
        """
        # Change the order status to SHIPPED and save
        self.order.status = "SHIPPED"
        self.order.save()

        # Assert that the create_invoice_for_order function was called once with the order's pk
        mock_create_invoice.assert_called_once_with(self.order.pk)

    @patch("orders.signals.create_invoice_for_order")
    def test_invoice_creation_not_triggered_on_other_statuses(self, mock_create_invoice):
        """
        Test that the invoice creation service is not called for other status changes.
        """
        # Change the order status to something other than SHIPPED
        self.order.status = "DELIVERED"
        self.order.save()

        # Assert that the function was not called
        mock_create_invoice.assert_not_called()

    @patch("orders.signals.create_invoice_for_order")
    def test_invoice_creation_not_triggered_on_order_creation(self, mock_create_invoice):
        """
        Test that the invoice creation is not triggered when a new order is created,
        even if its initial status is SHIPPED.
        """
        # The signal is connected during app loading. We can create a new order here.
        Order.objects.create(
            customer=self.customer,
            status="SHIPPED", # Create it directly with SHIPPED status
            shipping_fee=25.00,
            order_reference="ORDER-SIGNAL-789",
        )

        # The mock is for the signal handler, which should not have been called for 'created=True'
        mock_create_invoice.assert_not_called()

    @patch("orders.signals.create_invoice_for_order")
    def test_invoice_creation_not_triggered_if_invoice_exists(self, mock_create_invoice):
        """
        Test that invoice creation is not re-triggered if an invoice URL already exists.
        """
        # Set an initial invoice URL
        self.order.invoice_url = "http://example.com/existing_invoice"
        self.order.save()

        # Now, update the status to SHIPPED
        self.order.status = "SHIPPED"
        self.order.save()

        # The service should not be called because an invoice URL is already present
        mock_create_invoice.assert_not_called()
