import logging

from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Order
from .services import create_invoice_for_order

logger = logging.getLogger(__name__)

@receiver(post_save, sender=Order)
def order_post_save(sender, instance: Order, created: bool, **kwargs) -> None:
    """
    Handle post-save signals for the Order model.
    If the order status is updated to 'SHIPPED', create an invoice.
    """
    # We only want to trigger this when the order is updated to SHIPPED,
    # not when it's created, and only if an invoice doesn't already exist.
    if not created and instance.status == "SHIPPED" and not instance.invoice_url:
        try:
            logger.info(
                f"Order {instance.order_reference} status is SHIPPED. "
                "Triggering invoice creation."
            )
            create_invoice_for_order(instance.pk)
        except Exception as e:
            # The service layer already logs the specifics.
            # We log a higher-level message here.
            logger.error(
                f"Failed to initiate invoice creation for order "
                f"{instance.order_reference}. Error: {e}"
            )
