from django.urls import path
from . import views

urlpatterns = [
    path('payments/', views.PaymentCreateView.as_view(), name='payment-create'),
    path('payments/list/', views.PaymentListView.as_view(), name='payment-list'),
    path('payments/<int:pk>/', views.PaymentDetailView.as_view(), name='payment-detail'),
    path('payments/process/', views.process_payment, name='process-payment'),
    path('payments/<int:payment_id>/cancel/', views.cancel_payment, name='cancel-payment'),
    path('payments/<int:payment_id>/status/', views.payment_status, name='payment-status'),
]
