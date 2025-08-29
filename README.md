# Service Management API

A comprehensive Django-based service management system with JWT authentication, role-based access control, real-time notifications, and payment integration.

## Features

- **Authentication & Role Management**: JWT-based login/registration with client, worker, and admin roles
- **Payment System**: Fake payment integration (Payme/Click) with order status management
- **Real-time Notifications**: WebSocket-based notifications for workers and clients
- **Order Management**: Complete order lifecycle with role-based access control
- **API Documentation**: Swagger/OpenAPI documentation with drf-yasg

## Technology Stack

- **Backend**: Python, Django 4.2.7, Django REST Framework
- **Database**: PostgreSQL
- **Authentication**: JWT (djangorestframework-simplejwt)
- **Real-time**: Django Channels, WebSocket
- **Background Tasks**: Celery, Redis
- **API Documentation**: drf-yasg (Swagger/OpenAPI)
- **Authorization**: Django Groups and Permissions
- **Containerization**: Docker, Docker Compose

## Prerequisites

- Python 3.8+
- PostgreSQL
- Redis
- Docker & Docker Compose (optional)

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd service-management-api
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Setup**
   ```bash
   cp .env.example .env
   # Edit .env file with your configuration
   ```

5. **Database Setup**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python seed_data.py
   python manage.py createsuperuser
   ```

6. **Run the application**
   ```bash
   python manage.py runserver
   ```

7. **Start Celery worker** (in another terminal)
   ```bash
   celery -A config worker -l info
   ```

## Environment Variables

Copy `.env.example` to `.env` and configure:

```bash
# Django Settings
DEBUG=True
SECRET_KEY=your-secret-key

# Database Configuration
DB_NAME=service_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432

# Redis Configuration
CELERY_BROKER_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/0

# JWT Settings
JWT_ACCESS_TOKEN_LIFETIME=1
JWT_REFRESH_TOKEN_LIFETIME=24
```

## Docker Setup

1. **Start services**
   ```bash
   docker-compose up -d
   ```

2. **Run migrations**
   ```bash
   docker-compose exec web python manage.py migrate
   docker-compose exec web python seed_data.py
   ```

3. **Create superuser**
   ```bash
   docker-compose exec web python manage.py createsuperuser
   ```

## API Endpoints

### Authentication
- `POST /api/v1/auth/register/` - User registration
- `POST /api/v1/auth/login/` - User login
- `POST /api/v1/auth/refresh/` - Token refresh

### Users
- `GET /api/v1/users/profile/` - User profile
- `GET /api/v1/users/list/` - List users (admin only)

### Orders
- `GET /api/v1/orders/` - List orders
- `POST /api/v1/orders/` - Create order
- `GET /api/v1/orders/<id>/` - Order detail
- `PUT /api/v1/orders/<id>/` - Update order
- `POST /api/v1/orders/<id>/accept/` - Accept order (worker)
- `POST /api/v1/orders/<id>/complete/` - Complete order (worker)

### Services
- `GET /api/v1/services/` - List services
- `POST /api/v1/services/` - Create service (admin only)

### Payments
- `GET /api/v1/payments/list/` - List payments
- `POST /api/v1/payments/` - Create payment
- `GET /api/v1/payments/<id>/` - Payment detail
- `POST /api/v1/payments/process/` - Process payment
- `POST /api/v1/payments/<id>/cancel/` - Cancel payment
- `GET /api/v1/payments/<id>/status/` - Payment status

### Notifications
- `GET /api/v1/notifications/` - List notifications
- `PUT /api/v1/notifications/<id>/read/` - Mark as read

## WebSocket Endpoints

- `/ws/notifications/<user_id>/` - Real-time notifications

## User Roles & Permissions

- **Client Group**: Can create orders, view their own orders and payments
- **Worker Group**: Can view and accept orders in their specialization
- **Admin (Superuser)**: Full access to all data and operations

## Database Schema

### Users
- Custom User model with phone, address, specialization
- Role-based access through Django Groups

### Groups
- client: Basic user permissions
- worker: Order management permissions

### Orders
- Service selection, pricing, status tracking
- Worker assignment and completion

### Services
- Service categories and pricing
- Specialization-based worker matching

### Payments
- Order payment processing
- Status tracking (pending, processing, completed, failed, cancelled)
- Multiple payment methods (Payme, Click, Cash)
- Transaction ID and payment data storage

### Notifications
- Real-time WebSocket notifications
- Order status updates

## Payment System

The system supports multiple payment methods:

- **Payme**: Digital wallet payment processing
- **Click**: Card payment processing
- **Cash**: Manual cash payment recording

### Payment Flow
1. Client creates order
2. Payment is automatically created with 'pending' status
3. Client processes payment through chosen method
4. Payment status updates based on gateway response
5. Order status updates to 'paid' on successful payment

### Payment Statuses
- `pending`: Payment created, waiting for processing
- `processing`: Payment being processed by gateway
- `completed`: Payment successful
- `failed`: Payment failed
- `cancelled`: Payment cancelled by user

## Development

### Running Tests
```bash
python manage.py test
```

### Code Formatting
```bash
black .
isort .
```

### Database Reset
```bash
python manage.py flush
python seed_data.py
```

## Production Deployment

1. Set `DEBUG=False` in environment
2. Configure production database
3. Set secure `SECRET_KEY`
4. Configure static/media file serving
5. Set up proper CORS settings
6. Configure logging

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is licensed under the MIT License.
