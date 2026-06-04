from django.db import models

class Store(models.Model):
    """
    İşletme bilgilerini tutan model.
    """
    name: str = models.CharField(max_length=255, verbose_name="İşletme Adı")
    location_lat: float = models.FloatField(verbose_name="Enlem")
    location_lon: float = models.FloatField(verbose_name="Boylam")
    store_type: str = models.CharField(max_length=100, verbose_name="İşletme Tipi")

    def __str__(self) -> str:
        return str(self.name)


class SurprisePackage(models.Model):
    """
    Sürpriz paket bilgilerini tutan model.
    """
    store = models.ForeignKey(Store, on_delete=models.CASCADE, related_name="packages", verbose_name="İşletme")
    category: str = models.CharField(max_length=255, verbose_name="Kategori")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Fiyat")
    pickup_start_time = models.TimeField(verbose_name="Teslim Alım Başlangıç Saati")
    pickup_end_time = models.TimeField(verbose_name="Teslim Alım Bitiş Saati")
    quantity: int = models.IntegerField(default=0, verbose_name="Paket Sayısı")

    def __str__(self) -> str:
        return f"{self.store.name} - {self.category}"


class Customer(models.Model):
    """
    Müşteri bilgilerini tutan model.
    """
    name: str = models.CharField(max_length=255, verbose_name="Müşteri Adı")
    email: str = models.EmailField(unique=True, verbose_name="E-posta Adresi")

    def __str__(self) -> str:
        return str(self.name)


class Order(models.Model):
    """
    Sipariş bilgilerini tutan model.
    """
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="orders", verbose_name="Müşteri")
    package = models.ForeignKey(SurprisePackage, on_delete=models.CASCADE, related_name="orders", verbose_name="Sürpriz Paket")
    status: str = models.CharField(max_length=50, default="PENDING", verbose_name="Durum")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Oluşturulma Tarihi")

    def __str__(self) -> str:
        return f"Sipariş: {self.id} - {self.customer.name}"
