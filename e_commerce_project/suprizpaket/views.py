import json
from django.http import JsonResponse, HttpRequest, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.db import transaction
from .models import SurprisePackage, Customer, Order

def get_available_packages(request: HttpRequest) -> HttpResponse:
    """
    Mevcut sürpriz paketleri listeler.
    """
    if request.method == "GET":
        packages = SurprisePackage.objects.filter(quantity__gt=0).select_related('store')
        data = []
        for pkg in packages:
            data.append({
                "id": pkg.id,
                "store_name": pkg.store.name,
                "category": pkg.category,
                "price": float(pkg.price),
                "pickup_start": pkg.pickup_start_time.strftime('%H:%M'),
                "pickup_end": pkg.pickup_end_time.strftime('%H:%M'),
                "quantity": pkg.quantity,
            })
        return JsonResponse({"packages": data}, status=200)
    return JsonResponse({"error": "Sadece GET istekleri desteklenir."}, status=405)

@csrf_exempt
def create_order(request: HttpRequest) -> HttpResponse:
    """
    Sürpriz paket için sipariş oluşturur.
    Concurrency (eşzamanlılık) için select_for_update ve transaction.atomic kullanır.
    """
    if request.method == "POST":
        try:
            body = json.loads(request.body)
            customer_id = body.get("customer_id")
            package_id = body.get("package_id")

            if not customer_id or not package_id:
                return JsonResponse({"error": "Eksik parametre."}, status=400)

            with transaction.atomic():
                # Eşzamanlı yarış durumlarını önlemek için paketi kilitliyoruz.
                package = SurprisePackage.objects.select_for_update().get(id=package_id)
                customer = Customer.objects.get(id=customer_id)

                if package.quantity > 0:
                    package.quantity -= 1
                    package.save(update_fields=['quantity'])

                    order = Order.objects.create(
                        customer=customer,
                        package=package,
                        status="CONFIRMED"
                    )

                    return JsonResponse({
                        "message": "Sipariş başarıyla oluşturuldu.",
                        "order_id": order.id
                    }, status=201)
                else:
                    return JsonResponse({"error": "Paket tükenmiş."}, status=400)

        except SurprisePackage.DoesNotExist:
            return JsonResponse({"error": "Paket bulunamadı."}, status=404)
        except Customer.DoesNotExist:
            return JsonResponse({"error": "Müşteri bulunamadı."}, status=404)
        except Exception as e:
            # Gerçek uygulamalarda logging kütüphanesi kullanılmalıdır.
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "Sadece POST istekleri desteklenir."}, status=405)
