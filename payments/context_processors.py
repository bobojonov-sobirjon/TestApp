from .models import Payment

def payment_stats(request):
    if request.user.is_authenticated:
        if request.user.is_admin:
            payments = Payment.objects.all()
        else:
            payments = Payment.objects.filter(order__client=request.user)
        
        total_payments = payments.count()
        completed_payments = payments.filter(status='completed').count()
        pending_payments = payments.filter(status='pending').count()
        failed_payments = payments.filter(status='failed').count()
        
        return {
            'payment_stats': {
                'total': total_payments,
                'completed': completed_payments,
                'pending': pending_payments,
                'failed': failed_payments,
            }
        }
    return {'payment_stats': {}}
