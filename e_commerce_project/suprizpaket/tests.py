from django.test import TestCase, Client
from django.urls import reverse
from datetime import time
import json
from .models import Store, SurprisePackage, Customer, Order

class SuprizPaketTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.store = Store.objects.create(
            name="KurtarBunu Fırın",
            location_lat=41.0082,
            location_lon=28.9784,
            store_type="Fırın"
        )
        self.package = SurprisePackage.objects.create(
            store=self.store,
            category="Unlu Mamül",
            price="50.00",
            pickup_start_time=time(20, 0),
            pickup_end_time=time(22, 0),
            quantity=2
        )
        self.customer = Customer.objects.create(
            name="Ali Yılmaz",
            email="ali@example.com"
        )

    def test_get_available_packages(self):
        """Mevcut paketlerin listelendiğini test eder."""
        response = self.client.get(reverse('get_available_packages'))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertIn('packages', data)
        self.assertEqual(len(data['packages']), 1)
        self.assertEqual(data['packages'][0]['category'], "Unlu Mamül")

    def test_create_order_success(self):
        """Sipariş oluşturma işlemini test eder."""
        response = self.client.post(
            reverse('create_order'),
            json.dumps({"customer_id": self.customer.id, "package_id": self.package.id}),
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 201)
        data = response.json()
        self.assertIn("Sipariş başarıyla oluşturuldu.", data['message'])

        # Paket sayısının 1 azaldığını doğrula
        self.package.refresh_from_db()
        self.assertEqual(self.package.quantity, 1)

    def test_create_order_out_of_stock(self):
        """Stokta olmayan paket için sipariş reddini test eder."""
        self.package.quantity = 0
        self.package.save()

        response = self.client.post(
            reverse('create_order'),
            json.dumps({"customer_id": self.customer.id, "package_id": self.package.id}),
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 400)
        data = response.json()
        self.assertEqual(data['error'], "Paket tükenmiş.")
