from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.db.models import Q
from .models import Order, Service
from .serializers import (
    OrderCreateSerializer, 
    OrderDetailSerializer, 
    OrderUpdateSerializer,
    OrderListSerializer,
    ServiceSerializer
)
from .permissions import IsOwnerOrWorker, IsWorkerOrAdmin
from notifications.utils import send_order_notification

class ServiceListView(generics.ListAPIView):
    queryset = Service.objects.filter(is_active=True)
    serializer_class = ServiceSerializer
    permission_classes = [IsAuthenticated]

class OrderCreateView(generics.CreateAPIView):
    serializer_class = OrderCreateSerializer
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializer):
        order = serializer.save()
        send_order_notification(order, 'new_order')

class OrderListView(generics.ListAPIView):
    serializer_class = OrderListSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.is_admin:
            return Order.objects.all()
        elif user.is_worker:
            return Order.objects.filter(
                Q(worker=user) | Q(status='pending'),
                service__category=user.specialization
            )
        else:
            return Order.objects.filter(client=user)

class OrderDetailView(generics.RetrieveAPIView):
    serializer_class = OrderDetailSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrWorker]
    
    def get_queryset(self):
        user = self.request.user
        if user.is_admin:
            return Order.objects.all()
        elif user.is_worker:
            return Order.objects.filter(
                Q(worker=user) | Q(status='pending'),
                service__category=user.specialization
            )
        else:
            return Order.objects.filter(client=user)

class OrderUpdateView(generics.UpdateAPIView):
    serializer_class = OrderUpdateSerializer
    permission_classes = [IsAuthenticated, IsWorkerOrAdmin]
    
    def get_queryset(self):
        user = self.request.user
        if user.is_admin:
            return Order.objects.all()
        elif user.is_worker:
            return Order.objects.filter(
                Q(worker=user) | Q(status='pending'),
                service__category=user.specialization
            )
        else:
            return Order.objects.filter(client=user)
    
    def perform_update(self, serializer):
        order = serializer.save()
        if order.status == 'accepted':
            send_order_notification(order, 'order_accepted')
        elif order.status == 'completed':
            send_order_notification(order, 'order_completed')

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def accept_order(request, order_id):
    if not request.user.is_worker:
        return Response({'error': 'Only workers can accept orders'}, status=status.HTTP_403_FORBIDDEN)
    
    order = get_object_or_404(Order, id=order_id, status='pending')
    order.worker = request.user
    order.status = 'accepted'
    order.save()
    
    send_order_notification(order, 'order_accepted')
    
    return Response({'message': 'Order accepted successfully'})

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def complete_order(request, order_id):
    if not request.user.is_worker:
        return Response({'error': 'Only workers can complete orders'}, status=status.HTTP_403_FORBIDDEN)
    
    order = get_object_or_404(Order, id=order_id, worker=request.user, status='in_progress')
    order.status = 'completed'
    order.save()
    
    send_order_notification(order, 'order_completed')
    
    return Response({'message': 'Order completed successfully'})
