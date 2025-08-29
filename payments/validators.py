from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from decimal import Decimal
from .constants import MIN_PAYMENT_AMOUNT, MAX_PAYMENT_AMOUNT, PAYMENT_METHODS

def validate_payment_amount(value):
    """Validate payment amount is within acceptable range"""
    try:
        amount = Decimal(str(value))
        if amount < MIN_PAYMENT_AMOUNT:
            raise ValidationError(
                _('Payment amount must be at least %(min_amount)s UZS'),
                params={'min_amount': MIN_PAYMENT_AMOUNT}
            )
        if amount > MAX_PAYMENT_AMOUNT:
            raise ValidationError(
                _('Payment amount cannot exceed %(max_amount)s UZS'),
                params={'max_amount': MAX_PAYMENT_AMOUNT}
            )
    except (ValueError, TypeError):
        raise ValidationError(_('Invalid amount format'))

def validate_payment_method(value):
    """Validate payment method is supported"""
    valid_methods = [method[0] for method in PAYMENT_METHODS]
    if value not in valid_methods:
        raise ValidationError(
            _('%(value)s is not a valid payment method'),
            params={'value': value}
        )

def validate_transaction_id(value):
    """Validate transaction ID format"""
    if value and len(value) < 10:
        raise ValidationError(_('Transaction ID must be at least 10 characters long'))
    
    if value and not value.isalnum():
        raise ValidationError(_('Transaction ID can only contain letters and numbers'))

def validate_payment_status_transition(old_status, new_status):
    """Validate if payment status transition is allowed"""
    from .constants import ALLOWED_STATUS_TRANSITIONS
    
    allowed_transitions = ALLOWED_STATUS_TRANSITIONS.get(old_status, [])
    if new_status not in allowed_transitions:
        raise ValidationError(
            _('Status change from %(old_status)s to %(new_status)s is not allowed'),
            params={'old_status': old_status, 'new_status': new_status}
        )
