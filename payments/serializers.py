from rest_framework import serializers
from .models import Payment
from orders.serializers import OrderSerializer

class PaymentSerializer(serializers.ModelSerializer):
    order_details = OrderSerializer(source='order', read_only=True)
    
    class Meta:
        model = Payment
        fields = [
            'id', 'order', 'order_details', 'amount', 'payment_method',
            'status', 'transaction_id', 'payment_data', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'status', 'transaction_id', 'created_at', 'updated_at']

class PaymentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ['order', 'amount', 'payment_method']

class PaymentProcessSerializer(serializers.Serializer):
    payment_id = serializers.IntegerField()
    payment_data = serializers.JSONField(required=False)
    
    def validate_payment_id(self, value):
        try:
            payment = Payment.objects.get(id=value)
            if payment.status != 'pending':
                raise serializers.ValidationError("Payment is not in pending status")
            return value
        except Payment.DoesNotExist:
            raise serializers.ValidationError("Payment not found")

class PaymentStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ['id', 'status', 'transaction_id', 'updated_at']
        read_only_fields = ['id', 'transaction_id', 'updated_at']
