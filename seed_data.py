import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from orders.models import Service, Order
from payments.models import Payment
from django.db import transaction
from decimal import Decimal

User = get_user_model()

def seed_data():
    print("Seeding database with sample data...")
    
    with transaction.atomic():
        print("Creating groups...")
        client_group, created = Group.objects.get_or_create(name='client')
        if created:
            print("✓ Client group created")
        else:
            print("✓ Client group already exists")
            
        worker_group, created = Group.objects.get_or_create(name='worker')
        if created:
            print("✓ Worker group created")
        else:
            print("✓ Worker group already exists")
        
        print("Creating admin user...")
        admin_user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@service.com',
                'is_staff': True,
                'is_superuser': True
            }
        )
        if created:
            admin_user.set_password('admin123')
            admin_user.save()
            print("✓ Admin user created")
        else:
            print("✓ Admin user already exists")
        
        print("Creating worker users...")
        worker_data = [
            {
                'username': 'cleaner1',
                'email': 'cleaner1@service.com',
                'specialization': 'Cleaning',
                'phone': '+998901234568',
                'address': 'Tashkent, Uzbekistan'
            },
            {
                'username': 'plumber1',
                'email': 'plumber1@service.com',
                'specialization': 'Plumbing',
                'phone': '+998901234569',
                'address': 'Tashkent, Uzbekistan'
            },
            {
                'username': 'electrician1',
                'email': 'electrician1@service.com',
                'specialization': 'Electrical',
                'phone': '+998901234570',
                'address': 'Tashkent, Uzbekistan'
            }
        ]
        
        for worker_info in worker_data:
            worker, created = User.objects.get_or_create(
                username=worker_info['username'],
                defaults=worker_info
            )
            if created:
                worker.set_password('worker123')
                worker.save()
                worker.groups.add(worker_group)
                print(f"✓ Worker {worker.username} created")
            else:
                if not worker.groups.filter(name='worker').exists():
                    worker.groups.add(worker_group)
                print(f"✓ Worker {worker.username} already exists")
        
        print("Creating client users...")
        client_data = [
            {
                'username': 'client1',
                'email': 'client1@service.com',
                'phone': '+998901234571',
                'address': 'Tashkent, Uzbekistan'
            },
            {
                'username': 'client2',
                'email': 'client2@service.com',
                'phone': '+998901234572',
                'address': 'Tashkent, Uzbekistan'
            }
        ]
        
        for client_info in client_data:
            client, created = User.objects.get_or_create(
                username=client_info['username'],
                defaults=client_info
            )
            if created:
                client.set_password('client123')
                client.save()
                client.groups.add(client_group)
                print(f"✓ Client {client.username} created")
            else:
                if not client.groups.filter(name='client').exists():
                    client.groups.add(client_group)
                print(f"✓ Client {client.username} already exists")
        
        print("Creating services...")
        services_data = [
            {
                'name': 'House Cleaning',
                'description': 'Professional house cleaning service including dusting, vacuuming, and sanitizing',
                'price': Decimal('50.00'),
                'category': 'Cleaning'
            },
            {
                'name': 'Deep Carpet Cleaning',
                'description': 'Deep cleaning and stain removal for carpets and rugs',
                'price': Decimal('75.00'),
                'category': 'Cleaning'
            },
            {
                'name': 'Kitchen Cleaning',
                'description': 'Specialized kitchen cleaning including appliances and surfaces',
                'price': Decimal('60.00'),
                'category': 'Cleaning'
            },
            {
                'name': 'Pipe Repair',
                'description': 'Fix leaking pipes and plumbing issues',
                'price': Decimal('100.00'),
                'category': 'Plumbing'
            },
            {
                'name': 'Drain Unclogging',
                'description': 'Professional drain cleaning and unclogging service',
                'price': Decimal('80.00'),
                'category': 'Plumbing'
            },
            {
                'name': 'Faucet Installation',
                'description': 'Install new faucets and fixtures',
                'price': Decimal('120.00'),
                'category': 'Plumbing'
            },
            {
                'name': 'Electrical Wiring',
                'description': 'Install and repair electrical wiring and outlets',
                'price': Decimal('150.00'),
                'category': 'Electrical'
            },
            {
                'name': 'Light Fixture Installation',
                'description': 'Install and replace light fixtures and switches',
                'price': Decimal('90.00'),
                'category': 'Electrical'
            },
            {
                'name': 'Circuit Breaker Repair',
                'description': 'Fix circuit breaker issues and electrical problems',
                'price': Decimal('200.00'),
                'category': 'Electrical'
            }
        ]
        
        for service_info in services_data:
            service, created = Service.objects.get_or_create(
                name=service_info['name'],
                defaults=service_info
            )
            if created:
                print(f"✓ Service '{service.name}' created - ${service.price}")
            else:
                print(f"✓ Service '{service.name}' already exists")
        
        print("Creating sample orders and payments...")
        try:
            client1 = User.objects.get(username='client1')
            cleaner1 = User.objects.get(username='cleaner1')
            house_cleaning = Service.objects.get(name='House Cleaning')
            
            order, created = Order.objects.get_or_create(
                client=client1,
                service=house_cleaning,
                defaults={
                    'description': 'Need house cleaning for 2-bedroom apartment',
                    'address': 'Tashkent, Uzbekistan',
                    'scheduled_date': '2024-01-15',
                    'status': 'pending'
                }
            )
            
            if created:
                print(f"✓ Order created for {client1.username}")
                
                payment, payment_created = Payment.objects.get_or_create(
                    order=order,
                    defaults={
                        'amount': house_cleaning.price,
                        'payment_method': 'payme',
                        'status': 'pending'
                    }
                )
                
                if payment_created:
                    print(f"✓ Payment created for order #{order.id} - ${payment.amount}")
                else:
                    print(f"✓ Payment already exists for order #{order.id}")
            else:
                print(f"✓ Order already exists for {client1.username}")
                
        except Exception as e:
            print(f"⚠ Could not create sample order: {e}")
    
    print("\n" + "=" * 50)
    print("Database seeding completed!")
    print("\nDefault credentials:")
    print("Admin: admin / admin123")
    print("Workers: cleaner1/plumber1/electrician1 / worker123")
    print("Clients: client1/client2 / client123")
    print("\nYou can now run the Django server and test the system!")

if __name__ == "__main__":
    seed_data()
