import requests
import json
import time

BASE_URL = "http://localhost:8000/api/v1"

def test_system():
    print("Testing Service Management System...")
    print("=" * 50)
    
    session = requests.Session()
    
    print("\n1. Testing User Registration...")
    register_data = {
        "username": "testclient",
        "email": "client@test.com",
        "password": "testpass123",
        "password_confirm": "testpass123",
        "role": "client",
        "phone": "+998901234567",
        "address": "Tashkent, Uzbekistan"
    }
    
    response = session.post(f"{BASE_URL}/register/", json=register_data)
    if response.status_code == 201:
        print("✓ Client registration successful")
    else:
        print(f"✗ Client registration failed: {response.text}")
    
    print("\n2. Testing User Login...")
    login_data = {
        "username": "testclient",
        "password": "testpass123"
    }
    
    response = session.post(f"{BASE_URL}/login/", json=login_data)
    if response.status_code == 200:
        print("✓ Client login successful")
        token = response.json()['access']
        session.headers.update({'Authorization': f'Bearer {token}'})
    else:
        print(f"✗ Client login failed: {response.text}")
        return
    
    print("\n3. Testing Services List...")
    response = session.get(f"{BASE_URL}/services/")
    if response.status_code == 200:
        services = response.json()
        print(f"✓ Found {len(services)} services")
        if services:
            print(f"  - First service: {services[0]['name']} - ${services[0]['price']}")
    else:
        print(f"✗ Services list failed: {response.text}")
    
    print("\n4. Testing Order Creation...")
    if services:
        order_data = {
            "service": services[0]['id'],
            "description": "Test order for cleaning service",
            "address": "Test Address, Tashkent",
            "phone": "+998901234567"
        }
        
        response = session.post(f"{BASE_URL}/orders/", json=order_data)
        if response.status_code == 201:
            print("✓ Order creation successful")
            order_id = response.json()['id']
        else:
            print(f"✗ Order creation failed: {response.text}")
            return
    else:
        print("✗ No services available for order creation")
        return
    
    print("\n5. Testing Order List...")
    response = session.get(f"{BASE_URL}/orders/list/")
    if response.status_code == 200:
        orders = response.json()
        print(f"✓ Found {len(orders)} orders")
        if orders:
            print(f"  - Order status: {orders[0]['status']}")
    else:
        print(f"✗ Order list failed: {response.text}")
    
    print("\n6. Testing Payment Creation...")
    payment_data = {
        "order": order_id,
        "payment_method": "payme"
    }
    
    response = session.post(f"{BASE_URL}/payments/", json=payment_data)
    if response.status_code == 201:
        print("✓ Payment creation successful")
        payment_id = response.json()['id']
    else:
        print(f"✗ Payment creation failed: {response.text}")
    
    print("\n7. Testing Payment List...")
    response = session.get(f"{BASE_URL}/payments/list/")
    if response.status_code == 200:
        payments = response.json()
        print(f"✓ Found {len(payments)} payments")
        if payments:
            print(f"  - Payment status: {payments[0]['status']}")
    else:
        print(f"✗ Payment list failed: {response.text}")
    
    print("\n8. Testing Notifications...")
    response = session.get(f"{BASE_URL}/notifications/")
    if response.status_code == 200:
        notifications = response.json()
        print(f"✓ Found {len(notifications)} notifications")
        if notifications:
            print(f"  - Latest notification: {notifications[0]['title']}")
    else:
        print(f"✗ Notifications failed: {response.text}")
    
    print("\n9. Testing User Profile...")
    response = session.get(f"{BASE_URL}/profile/")
    if response.status_code == 200:
        profile = response.json()
        print("✓ Profile retrieval successful")
        print(f"  - Username: {profile['username']}")
        print(f"  - Role: {profile['role']}")
        print(f"  - Email: {profile['email']}")
    else:
        print(f"✗ Profile retrieval failed: {response.text}")
    
    print("\n" + "=" * 50)
    print("System test completed!")
    print("\nTo test WebSocket notifications:")
    print("1. Connect to: ws://localhost:8000/ws/notifications/")
    print("2. Use the JWT token for authentication")
    print("3. Create new orders to see real-time notifications")

if __name__ == "__main__":
    test_system()
