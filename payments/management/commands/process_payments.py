from django.core.management.base import BaseCommand
from payments.models import Payment
from payments.services import PaymentService

class Command(BaseCommand):
    help = 'Process pending payments'

    def add_arguments(self, parser):
        parser.add_argument(
            '--payment-id',
            type=int,
            help='Process specific payment by ID'
        )
        parser.add_argument(
            '--method',
            type=str,
            choices=['payme', 'click', 'cash'],
            help='Process payments with specific method'
        )

    def handle(self, *args, **options):
        payment_service = PaymentService()
        
        if options['payment_id']:
            try:
                payment = Payment.objects.get(id=options['payment_id'])
                self.stdout.write(f"Processing payment {payment.id}...")
                result = payment_service.process_payment(payment)
                self.stdout.write(
                    self.style.SUCCESS(f"Payment {payment.id}: {result['message']}")
                )
            except Payment.DoesNotExist:
                self.stdout.write(
                    self.style.ERROR(f"Payment {options['payment_id']} not found")
                )
        else:
            filters = {'status': 'pending'}
            if options['method']:
                filters['payment_method'] = options['method']
            
            payments = Payment.objects.filter(**filters)
            self.stdout.write(f"Found {payments.count()} pending payments")
            
            for payment in payments:
                self.stdout.write(f"Processing payment {payment.id}...")
                result = payment_service.process_payment(payment)
                self.stdout.write(
                    self.style.SUCCESS(f"Payment {payment.id}: {result['message']}")
                )
        
        self.stdout.write(
            self.style.SUCCESS("Payment processing completed!")
        )
