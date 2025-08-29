from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from .models import Notification
from django.contrib.auth.models import Group
from django.contrib.contenttypes.models import ContentType
import json

def send_order_notification(order, notification_type):
    channel_layer = get_channel_layer()
    
    if notification_type == 'new_order':
        title = "New Order Created"
        message = f"New order #{order.id} has been created for {order.service.name}"
        
        notification = Notification.objects.create(
            recipient=order.client,
            notification_type=notification_type,
            title=title,
            message=message,
            content_type=ContentType.objects.get_for_model(order),
            object_id=order.id
        )
        
        async_to_sync(channel_layer.group_send)(
            f"notifications_{order.client.id}",
            {
                'type': 'send_notification',
                'notification': {
                    'id': notification.id,
                    'type': notification_type,
                    'title': title,
                    'message': message,
                    'created_at': notification.created_at.isoformat()
                }
            }
        )
        
        worker_group = Group.objects.filter(name='worker').first()
        if worker_group:
            workers = worker_group.user_set.filter(specialization=order.service.category)
            for worker in workers:
                notification = Notification.objects.create(
                    recipient=worker,
                    notification_type=notification_type,
                    title=title,
                    message=message,
                    content_type=ContentType.objects.get_for_model(order),
                    object_id=order.id
                )
                
                async_to_sync(channel_layer.group_send)(
                    f"notifications_{worker.id}",
                    {
                        'type': 'send_notification',
                        'notification': {
                            'id': notification.id,
                            'type': notification_type,
                            'title': title,
                            'message': message,
                            'created_at': notification.created_at.isoformat()
                        }
                    }
                )
    
    elif notification_type == 'order_accepted':
        title = "Order Accepted"
        message = f"Your order #{order.id} has been accepted by {order.worker.username}"
        
        notification = Notification.objects.create(
            recipient=order.client,
            notification_type=notification_type,
            title=title,
            message=message,
            content_type=ContentType.objects.get_for_model(order),
            object_id=order.id
        )
        
        async_to_sync(channel_layer.group_send)(
            f"notifications_{order.client.id}",
            {
                'type': 'send_notification',
                'notification': {
                    'id': notification.id,
                    'type': notification_type,
                    'title': title,
                    'message': message,
                    'created_at': notification.created_at.isoformat()
                }
            }
        )
    
    elif notification_type == 'order_completed':
        title = "Order Completed"
        message = f"Your order #{order.id} has been completed by {order.worker.username}"
        
        notification = Notification.objects.create(
            recipient=order.client,
            notification_type=notification_type,
            title=title,
            message=message,
            content_type=ContentType.objects.get_for_model(order),
            object_id=order.id
        )
        
        async_to_sync(channel_layer.group_send)(
            f"notifications_{order.client.id}",
            {
                'type': 'send_notification',
                'notification': {
                    'id': notification.id,
                    'type': notification_type,
                    'title': title,
                    'message': message,
                    'created_at': notification.created_at.isoformat()
                }
            }
        )
