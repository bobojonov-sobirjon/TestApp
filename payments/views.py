from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Payment
from .serializers import (
    PaymentSerializer, PaymentCreateSerializer, 
    PaymentProcessSerializer, PaymentStatusSerializer
)
from .permissions import IsOrderOwner
from .services import PaymentService

class PaymentListView(generics.ListAPIView):
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_admin:
            return Payment.objects.all()
        else:
            return Payment.objects.filter(order__client=user)

class PaymentDetailView(generics.RetrieveAPIView):
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated, IsOrderOwner]

    def get_queryset(self):
        user = self.request.user
        if user.is_admin:
            return Payment.objects.all()
        else:
            return Payment.objects.filter(order__client=user)

class PaymentCreateView(generics.CreateAPIView):
    serializer_class = PaymentCreateSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        payment = serializer.save()
        payment_service = PaymentService()
        payment_service.process_payment(payment)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def process_payment(request):
    serializer = PaymentProcessSerializer(data=request.data)
    if serializer.is_valid():
        payment_id = serializer.validated_data['payment_id']
        payment_data = serializer.validated_data.get('payment_data', {})
        
        try:
            payment = Payment.objects.get(id=payment_id)
            
            if payment.order.client != request.user and not request.user.is_admin:
                return Response(
                    {'error': 'You can only process your own payments'}, 
                    status=status.HTTP_403_FORBIDDEN
                )
            
            payment_service = PaymentService()
            result = payment_service.process_payment(payment, payment_data)
            
            return Response(result, status=status.HTTP_200_OK)
            
        except Payment.DoesNotExist:
            return Response(
                {'error': 'Payment not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def cancel_payment(request, payment_id):
    try:
        payment = Payment.objects.get(id=payment_id)
        
        if payment.order.client != request.user and not request.user.is_admin:
            return Response(
                {'error': 'You can only cancel your own payments'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        if payment.status not in ['pending', 'processing']:
            return Response(
                {'error': 'Payment cannot be cancelled'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        payment_service = PaymentService()
        result = payment_service.cancel_payment(payment)
        
        return Response(result, status=status.HTTP_200_OK)
        
    except Payment.DoesNotExist:
        return Response(
            {'error': 'Payment not found'}, 
            status=status.HTTP_404_NOT_FOUND
        )

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def payment_status(request, payment_id):
    try:
        payment = Payment.objects.get(id=payment_id)
        
        if payment.order.client != request.user and not request.user.is_admin:
            return Response(
                {'error': 'Access denied'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        serializer = PaymentStatusSerializer(payment)
        return Response(serializer.data)
        
    except Payment.DoesNotExist:
        return Response(
            {'error': 'Payment not found'}, 
            status=status.HTTP_404_NOT_FOUND
        )
