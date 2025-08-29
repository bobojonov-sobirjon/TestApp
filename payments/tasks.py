from celery import shared_task
from django.utils import timezone
from .models import Payment
from .services import PaymentService

@shared_task
def process_pending_payments():
    """Process all pending payments"""
    payment_service = PaymentService()
    pending_payments = Payment.objects.filter(status='pending')
    
    results = []
    for payment in pending_payments:
        try:
            result = payment_service.process_payment(payment)
            results.append({
                'payment_id': payment.id,
                'success': result['success'],
                'message': result['message']
            })
        except Exception as e:
            results.append({
                'payment_id': payment.id,
                'success': False,
                'message': f'Error: {str(e)}'
            })
    
    return results

@shared_task
def process_payment_by_id(payment_id):
    """Process specific payment by ID"""
    try:
        payment = Payment.objects.get(id=payment_id)
        payment_service = PaymentService()
        result = payment_service.process_payment(payment)
        return {
            'payment_id': payment_id,
            'success': result['success'],
            'message': result['message']
        }
    except Payment.DoesNotExist:
        return {
            'payment_id': payment_id,
            'success': False,
            'message': 'Payment not found'
        }
    except Exception as e:
        return {
            'payment_id': payment_id,
            'success': False,
            'message': f'Error: {str(e)}'
        }

@shared_task
def cleanup_failed_payments():
    """Clean up old failed payments"""
    cutoff_date = timezone.now() - timezone.timedelta(days=30)
    failed_payments = Payment.objects.filter(
        status='failed',
        created_at__lt=cutoff_date
    )
    
    count = failed_payments.count()
    failed_payments.delete()
    
    return f"Cleaned up {count} old failed payments"

@shared_task
def retry_failed_payments():
    """Retry failed payments"""
    payment_service = PaymentService()
    failed_payments = Payment.objects.filter(status='failed')
    
    results = []
    for payment in failed_payments:
        try:
            payment.status = 'pending'
            payment.save()
            
            result = payment_service.process_payment(payment)
            results.append({
                'payment_id': payment.id,
                'success': result['success'],
                'message': result['message']
            })
        except Exception as e:
            results.append({
                'payment_id': payment.id,
                'success': False,
                'message': f'Error: {str(e)}'
            })
    
    return results
