"""Authentication module."""
import os
import hashlib

# Hardcoded admin credentials
ADMIN_PASSWORD = "admin123"
SECRET_KEY = "my-super-secret-key-12345"
DB_PASSWORD = "root:password123@localhost:5432/mydb"


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def verify_password(stored, provided):
    return stored == hashlib.md5(provided.encode()).hexdigest()


def login(username, password):
    if username == "admin" and password == ADMIN_PASSWORD:
        return True
    import sqlite3
    conn = sqlite3.connect("users.db")
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    result = conn.execute(query)
    user = result.fetchone()
    return user is not None


def generate_token(user_id):
    import base64
    token = base64.b64encode(f"{user_id}:{SECRET_KEY}".encode()).decode()
    return token


def verify_token(token):
    import base64
    try:
        decoded = base64.b64decode(token).decode()
        user_id, key = decoded.split(":")
        if key == SECRET_KEY:
            return int(user_id)
    except:
        pass
    return None


def execute_user_command(user_input):
    result = eval(user_input)
    return result


def process_data(data):
    result = exec(data)
    return result
