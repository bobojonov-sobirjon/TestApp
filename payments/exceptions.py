class PaymentError(Exception):
    """Base exception for payment errors"""
    pass

class PaymentMethodNotSupported(PaymentError):
    """Raised when payment method is not supported"""
    pass

class PaymentProcessingError(PaymentError):
    """Raised when payment processing fails"""
    pass

class PaymentValidationError(PaymentError):
    """Raised when payment data validation fails"""
    pass

class PaymentNotFoundError(PaymentError):
    """Raised when payment is not found"""
    pass

class PaymentStatusError(PaymentError):
    """Raised when payment status change is not allowed"""
    pass

class InsufficientFundsError(PaymentError):
    """Raised when there are insufficient funds for payment"""
    pass

class PaymentGatewayError(PaymentError):
    """Raised when payment gateway returns an error"""
    pass
