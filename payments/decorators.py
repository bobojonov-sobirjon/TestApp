from functools import wraps
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import Payment

def payment_owner_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        payment_id = kwargs.get('payment_id') or kwargs.get('pk')
        if payment_id:
            try:
                payment = Payment.objects.get(id=payment_id)
                if payment.order.client != request.user and not request.user.is_admin:
                    return JsonResponse(
                        {'error': 'Access denied'}, 
                        status=403
                    )
            except Payment.DoesNotExist:
                return JsonResponse(
                    {'error': 'Payment not found'}, 
                    status=404
                )
        return view_func(request, *args, **kwargs)
    return wrapper

def payment_method_required(methods):
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            payment_method = request.POST.get('payment_method') or request.GET.get('payment_method')
            if payment_method not in methods:
                return JsonResponse(
                    {'error': f'Payment method must be one of: {", ".join(methods)}'}, 
                    status=400
                )
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator
