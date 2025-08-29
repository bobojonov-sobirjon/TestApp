import uuid
from decimal import Decimal
from django.utils import timezone

def generate_transaction_id(prefix=''):
    timestamp = timezone.now().strftime('%Y%m%d%H%M%S')
    unique_id = uuid.uuid4().hex[:8]
    return f"{prefix}{timestamp}{unique_id}"

def format_amount(amount):
    if isinstance(amount, (int, float)):
        return Decimal(str(amount)).quantize(Decimal('0.01'))
    return amount

def validate_payment_data(payment_data):
    required_fields = ['amount', 'payment_method']
    errors = []
    
    for field in required_fields:
        if field not in payment_data:
            errors.append(f"Missing required field: {field}")
    
    if 'amount' in payment_data:
        try:
            amount = Decimal(str(payment_data['amount']))
            if amount <= 0:
                errors.append("Amount must be greater than 0")
        except (ValueError, TypeError):
            errors.append("Invalid amount format")
    
    if 'payment_method' in payment_data:
        valid_methods = ['payme', 'click', 'cash']
        if payment_data['payment_method'] not in valid_methods:
            errors.append(f"Invalid payment method. Must be one of: {', '.join(valid_methods)}")
    
    return errors

def get_payment_summary(payments):
    total_amount = sum(payment.amount for payment in payments)
    completed_amount = sum(payment.amount for payment in payments if payment.status == 'completed')
    pending_amount = sum(payment.amount for payment in payments if payment.status == 'pending')
    failed_amount = sum(payment.amount for payment in payments if payment.status == 'failed')
    
    return {
        'total_amount': total_amount,
        'completed_amount': completed_amount,
        'pending_amount': pending_amount,
        'failed_amount': failed_amount,
        'total_count': len(payments),
        'completed_count': len([p for p in payments if p.status == 'completed']),
        'pending_count': len([p for p in payments if p.status == 'pending']),
        'failed_count': len([p for p in payments if p.status == 'failed']),
    }
