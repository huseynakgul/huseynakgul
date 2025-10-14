import logging
from decimal import Decimal
from typing import Any, Dict, List

import requests
from django.conf import settings
from django.db import transaction

from .models import Order

logger = logging.getLogger(__name__)

def create_invoice_for_order(order_id: int) -> None:
    """
    Creates an invoice for a given order by calling the HizliFatura API.
    """
    try:
        with transaction.atomic():
            # Fetch the order with related customer and items
            order = (
                Order.objects.select_related("customer")
                .prefetch_related("items")
                .get(pk=order_id)
            )

            # Prepare the data for the invoice API
            items_data: List[Dict[str, Any]] = [
                {
                    "product_name": item.product_name,
                    "quantity": item.quantity,
                    "unit_price": float(item.unit_price),
                    "vat_rate": item.vat_rate,
                }
                for item in order.items.all()
            ]

            invoice_data: Dict[str, Any] = {
                "customer_info": {
                    "name": order.customer.name,
                    "tax_id": order.customer.tax_id,
                },
                "items": items_data,
                "shipping_fee": float(order.shipping_fee),
                "order_reference": order.order_reference,
            }

            # Get API key from settings
            api_key = getattr(settings, "HIZLIFATURA_API_KEY", None)
            if not api_key:
                logger.error("HIZLIFATURA_API_KEY is not configured.")
                raise Exception("API key for HizliFatura is not configured.")

            # Make the API request
            api_url = "https://api.hizlifatura.com/v1/invoices"
            headers = {"X-API-KEY": api_key, "Content-Type": "application/json"}

            response = requests.post(api_url, json=invoice_data, headers=headers)
            response.raise_for_status()  # Raise an exception for 4xx or 5xx status codes

            # Save the invoice URL from the response
            response_data = response.json()
            invoice_url = response_data.get("invoice_url")

            if invoice_url:
                order.invoice_url = invoice_url
                order.save(update_fields=["invoice_url"])
                logger.info(
                    f"Successfully created invoice for order {order.order_reference}"
                )

    except Order.DoesNotExist:
        logger.error(f"Order with id {order_id} does not exist.")
        raise
    except requests.exceptions.RequestException as e:
        logger.error(
            f"Failed to create invoice for order {order_id}. API request failed: {e}"
        )
        raise
    except Exception as e:
        logger.error(f"An unexpected error occurred for order {order_id}: {e}")
        raise
