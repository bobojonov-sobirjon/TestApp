from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from orders.models import Order
from .models import Payment

@receiver(post_save, sender=Order)
def create_payment_for_order(sender, instance, created, **kwargs):
    """Create payment when order is created"""
    if created and instance.status == 'pending':
        Payment.objects.create(
            order=instance,
            amount=instance.service.price,
            payment_method='payme',
            status='pending'
        )

@receiver(pre_save, sender=Order)
def update_payment_on_order_status_change(sender, instance, **kwargs):
    """Update payment status when order status changes"""
    if instance.pk:
        try:
            old_instance = Order.objects.get(pk=instance.pk)
            if old_instance.status != instance.status:
                if instance.status == 'paid':
                    payment = Payment.objects.filter(order=instance).first()
                    if payment and payment.status == 'pending':
                        payment.status = 'completed'
                        payment.save()
                elif instance.status == 'cancelled':
                    payment = Payment.objects.filter(order=instance).first()
                    if payment and payment.status in ['pending', 'processing']:
                        payment.status = 'cancelled'
                        payment.save()
        except Order.DoesNotExist:
            pass

@receiver(post_save, sender=Payment)
def update_order_on_payment_status_change(sender, instance, **kwargs):
    """Update order status when payment status changes"""
    if instance.status == 'completed' and instance.order.status != 'paid':
        instance.order.status = 'paid'
        instance.order.save()
    elif instance.status == 'cancelled' and instance.order.status == 'pending':
        instance.order.status = 'cancelled'
        instance.order.save()
