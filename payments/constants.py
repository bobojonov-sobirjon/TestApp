# Payment Methods
PAYMENT_METHODS = [
    ('payme', 'Payme'),
    ('click', 'Click'),
    ('cash', 'Cash'),
]

# Payment Statuses
PAYMENT_STATUSES = [
    ('pending', 'Pending'),
    ('processing', 'Processing'),
    ('completed', 'Completed'),
    ('failed', 'Failed'),
    ('cancelled', 'Cancelled'),
]

# Payment Gateway Names
PAYMENT_GATEWAYS = {
    'payme': 'Payme',
    'click': 'Click',
    'cash': 'Cash',
}

# Payment Status Transitions
ALLOWED_STATUS_TRANSITIONS = {
    'pending': ['processing', 'cancelled'],
    'processing': ['completed', 'failed', 'cancelled'],
    'completed': [],
    'failed': ['pending'],
    'cancelled': [],
}

# Payment Amount Limits
MIN_PAYMENT_AMOUNT = 1000  # 1000 UZS
MAX_PAYMENT_AMOUNT = 10000000  # 10,000,000 UZS

# Transaction ID Prefixes
TRANSACTION_ID_PREFIXES = {
    'payme': 'PM',
    'click': 'CL',
    'cash': 'CS',
}

# Payment Processing Timeouts (in seconds)
PAYMENT_TIMEOUTS = {
    'payme': 300,  # 5 minutes
    'click': 300,  # 5 minutes
    'cash': 0,     # Immediate
}

# Error Codes
ERROR_CODES = {
    'INVALID_STATUS': 'PAY001',
    'UNSUPPORTED_METHOD': 'PAY002',
    'PROCESSING_ERROR': 'PAY003',
    'PAYMENT_FAILED': 'PAY004',
    'CANCELLATION_NOT_ALLOWED': 'PAY005',
    'INSUFFICIENT_FUNDS': 'PAY006',
    'GATEWAY_ERROR': 'PAY007',
}
