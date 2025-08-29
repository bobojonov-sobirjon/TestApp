from django.test import TestCase
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from orders.models import Service, Order
from .models import Payment
from .services import PaymentService
from decimal import Decimal

User = get_user_model()

class PaymentModelTest(TestCase):
    def setUp(self):
        self.client_group = Group.objects.create(name='client')
        self.worker_group = Group.objects.create(name='worker')
        
        self.client = User.objects.create_user(
            username='testclient',
            email='client@test.com',
            password='testpass123'
        )
        self.client.groups.add(self.client_group)
        
        self.service = Service.objects.create(
            name='Test Service',
            description='Test service description',
            price=Decimal('100.00'),
            category='Test'
        )
        
        self.order = Order.objects.create(
            client=self.client,
            service=self.service,
            description='Test order',
            address='Test address',
            scheduled_date='2024-01-15',
            status='pending'
        )
    
    def test_payment_creation(self):
        payment = Payment.objects.create(
            order=self.order,
            amount=self.service.price,
            payment_method='payme',
            status='pending'
        )
        
        self.assertEqual(payment.amount, Decimal('100.00'))
        self.assertEqual(payment.payment_method, 'payme')
        self.assertEqual(payment.status, 'pending')
        self.assertIsNone(payment.transaction_id)
    
    def test_payment_properties(self):
        payment = Payment.objects.create(
            order=self.order,
            amount=self.service.price,
            payment_method='payme',
            status='completed'
        )
        
        self.assertTrue(payment.is_successful)
        self.assertFalse(payment.is_failed)
        
        payment.status = 'failed'
        payment.save()
        
        self.assertFalse(payment.is_successful)
        self.assertTrue(payment.is_failed)

class PaymentServiceTest(TestCase):
    def setUp(self):
        self.client_group = Group.objects.create(name='client')
        self.client = User.objects.create_user(
            username='testclient',
            email='client@test.com',
            password='testpass123'
        )
        self.client.groups.add(self.client_group)
        
        self.service = Service.objects.create(
            name='Test Service',
            description='Test service description',
            price=Decimal('100.00'),
            category='Test'
        )
        
        self.order = Order.objects.create(
            client=self.client,
            service=self.service,
            description='Test order',
            address='Test address',
            scheduled_date='2024-01-15',
            status='pending'
        )
        
        self.payment = Payment.objects.create(
            order=self.order,
            amount=self.service.price,
            payment_method='payme',
            status='pending'
        )
        
        self.payment_service = PaymentService()
    
    def test_process_payme_payment(self):
        result = self.payment_service.process_payment(self.payment)
        
        self.assertIn('success', result)
        self.assertIn('message', result)
        
        if result['success']:
            self.assertEqual(self.payment.status, 'completed')
            self.assertEqual(self.order.status, 'paid')
        else:
            self.assertEqual(self.payment.status, 'failed')
    
    def test_cancel_payment(self):
        result = self.payment_service.cancel_payment(self.payment)
        
        self.assertTrue(result['success'])
        self.assertEqual(self.payment.status, 'cancelled')
    
    def test_cancel_completed_payment(self):
        self.payment.status = 'completed'
        self.payment.save()
        
        result = self.payment_service.cancel_payment(self.payment)
        
        self.assertFalse(result['success'])
        self.assertEqual(self.payment.status, 'completed')
