import uuid
from django.utils import timezone
from .models import Payment

class PaymentService:
    def __init__(self):
        self.payment_gateways = {
            'payme': self._process_payme_payment,
            'click': self._process_click_payment,
            'cash': self._process_cash_payment,
        }
    
    def process_payment(self, payment, payment_data=None):
        if payment.status != 'pending':
            return {
                'success': False,
                'message': 'Payment is not in pending status',
                'error_code': 'INVALID_STATUS'
            }
        
        payment.status = 'processing'
        payment.save()
        
        try:
            gateway_method = self.payment_gateways.get(payment.payment_method)
            if gateway_method:
                result = gateway_method(payment, payment_data or {})
                self._update_payment_status(payment, result)
                return result
            else:
                return {
                    'success': False,
                    'message': 'Unsupported payment method',
                    'error_code': 'UNSUPPORTED_METHOD'
                }
        except Exception as e:
            payment.status = 'failed'
            payment.payment_data = {'error': str(e)}
            payment.save()
            return {
                'success': False,
                'message': 'Payment processing failed',
                'error_code': 'PROCESSING_ERROR',
                'error_details': str(e)
            }
    
    def _process_payme_payment(self, payment, payment_data):
        transaction_id = f"payme_{uuid.uuid4().hex[:16]}"
        
        if self._simulate_payment_success():
            return {
                'success': True,
                'message': 'Payment processed successfully via Payme',
                'transaction_id': transaction_id,
                'payment_data': {
                    'gateway': 'payme',
                    'transaction_id': transaction_id,
                    'processed_at': timezone.now().isoformat(),
                    'gateway_data': payment_data
                }
            }
        else:
            return {
                'success': False,
                'message': 'Payment failed via Payme',
                'error_code': 'PAYMENT_FAILED',
                'payment_data': {
                    'gateway': 'payme',
                    'error': 'Payment gateway error',
                    'gateway_data': payment_data
                }
            }
    
    def _process_click_payment(self, payment, payment_data):
        transaction_id = f"click_{uuid.uuid4().hex[:16]}"
        
        if self._simulate_payment_success():
            return {
                'success': True,
                'message': 'Payment processed successfully via Click',
                'transaction_id': transaction_id,
                'payment_data': {
                    'gateway': 'click',
                    'transaction_id': transaction_id,
                    'processed_at': timezone.now().isoformat(),
                    'gateway_data': payment_data
                }
            }
        else:
            return {
                'success': False,
                'message': 'Payment failed via Click',
                'error_code': 'PAYMENT_FAILED',
                'payment_data': {
                    'gateway': 'click',
                    'error': 'Payment gateway error',
                    'gateway_data': payment_data
                }
            }
    
    def _process_cash_payment(self, payment, payment_data):
        transaction_id = f"cash_{uuid.uuid4().hex[:16]}"
        
        return {
            'success': True,
            'message': 'Cash payment recorded successfully',
            'transaction_id': transaction_id,
            'payment_data': {
                'gateway': 'cash',
                'transaction_id': transaction_id,
                'recorded_at': timezone.now().isoformat(),
                'notes': payment_data.get('notes', 'Cash payment')
            }
        }
    
    def cancel_payment(self, payment):
        if payment.status not in ['pending', 'processing']:
            return {
                'success': False,
                'message': 'Payment cannot be cancelled',
                'error_code': 'CANCELLATION_NOT_ALLOWED'
            }
        
        payment.status = 'cancelled'
        payment.payment_data = {
            **payment.payment_data,
            'cancelled_at': timezone.now().isoformat(),
            'cancelled_by': 'user'
        }
        payment.save()
        
        return {
            'success': True,
            'message': 'Payment cancelled successfully',
            'payment_id': payment.id
        }
    
    def _update_payment_status(self, payment, result):
        if result['success']:
            payment.status = 'completed'
            payment.transaction_id = result['transaction_id']
            payment.payment_data = result['payment_data']
            
            order = payment.order
            order.status = 'paid'
            order.save()
        else:
            payment.status = 'failed'
            payment.payment_data = result['payment_data']
        
        payment.save()
    
    def _simulate_payment_success(self):
        import random
        return random.random() > 0.2
