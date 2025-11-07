"""
Example AI-generated code with intentional issues for review practice.
This file contains common problems found in AI-generated code.
"""

# Example 1: SQL Injection vulnerability
def get_user(user_id):
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return db.execute(query)

# Example 2: Hardcoded credentials
api_key = "sk-1234567890abcdef"
password = "admin123"

# Example 3: Missing error handling
def process_order(order_data):
    user = User.objects.get(email=order_data['email'])
    total = calculate_total(order_data['items'])
    order = Order(user=user, total=total)
    order.save()
    return order

# Example 4: Poor variable naming
def calc(x, y, z):
    a = x + y
    b = a * z
    return b

# Example 5: Missing input validation
def create_user(data):
    user = User(
        name=data['name'],
        email=data['email'],
        age=data['age']
    )
    user.save()
    return user

