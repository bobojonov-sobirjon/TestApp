from rest_framework import serializers
from .models import Order, Service
from users.serializers import UserProfileSerializer

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = '__all__'

class OrderCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['service', 'description', 'address', 'phone']
    
    def create(self, validated_data):
        validated_data['client'] = self.context['request'].user
        return super().create(validated_data)

class OrderDetailSerializer(serializers.ModelSerializer):
    client = UserProfileSerializer(read_only=True)
    worker = UserProfileSerializer(read_only=True)
    service = ServiceSerializer(read_only=True)
    
    class Meta:
        model = Order
        fields = '__all__'

class OrderUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['status', 'worker']
    
    def validate(self, attrs):
        user = self.context['request'].user
        if user.role == 'worker' and 'worker' in attrs:
            attrs['worker'] = user
        return attrs

class OrderListSerializer(serializers.ModelSerializer):
    service_name = serializers.CharField(source='service.name', read_only=True)
    client_name = serializers.CharField(source='client.username', read_only=True)
    worker_name = serializers.CharField(source='worker.username', read_only=True)
    
    class Meta:
        model = Order
        fields = ['id', 'service_name', 'client_name', 'worker_name', 'status', 'total_price', 'created_at', 'address']
