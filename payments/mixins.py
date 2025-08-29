from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from .models import Payment

class PaymentOwnerMixin(LoginRequiredMixin):
    """Mixin to ensure user owns the payment or is admin"""
    
    def dispatch(self, request, *args, **kwargs):
        payment = self.get_object()
        if not (request.user.is_admin or payment.order.client == request.user):
            raise PermissionDenied("You don't have permission to access this payment")
        return super().dispatch(request, *args, **kwargs)

class PaymentMethodMixin:
    """Mixin to validate payment method"""
    
    def get_payment_method(self):
        return self.request.POST.get('payment_method') or self.request.GET.get('payment_method')
    
    def validate_payment_method(self):
        payment_method = self.get_payment_method()
        valid_methods = ['payme', 'click', 'cash']
        if payment_method not in valid_methods:
            raise ValueError(f"Invalid payment method. Must be one of: {', '.join(valid_methods)}")
        return payment_method

class PaymentStatusMixin:
    """Mixin to handle payment status changes"""
    
    def can_change_status(self, payment, new_status):
        allowed_transitions = {
            'pending': ['processing', 'cancelled'],
            'processing': ['completed', 'failed', 'cancelled'],
            'completed': [],
            'failed': ['pending'],
            'cancelled': [],
        }
        
        current_status = payment.status
        return new_status in allowed_transitions.get(current_status, [])
    
    def update_payment_status(self, payment, new_status, **kwargs):
        if not self.can_change_status(payment, new_status):
            raise ValueError(f"Cannot change status from {payment.status} to {new_status}")
        
        payment.status = new_status
        for key, value in kwargs.items():
            setattr(payment, key, value)
        payment.save()
        
        return payment
