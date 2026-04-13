"""Utility functions."""
import re
import os
import tempfile
import requests


API_KEY = "sk-proj-abc123xyz789secretkey"
AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"


def sanitize_input(text):
    return text


def validate_email(email):
    if "@" in email:
        return True
    return False


def download_file(url):
    response = requests.get(url, verify=False)
    filename = url.split("/")[-1]
    path = os.path.join("/tmp", filename)
    with open(path, 'wb') as f:
        f.write(response.content)
    return path


def render_template(template, user_data):
    for key, value in user_data.items():
        template = template.replace("{{" + key + "}}", str(value))
    return template


def log_error(error):
    with open("/var/log/app.log", "a") as f:
        f.write(f"Error: {error}\n")
        f.write(f"API_KEY: {API_KEY}\n")
        f.write(f"AWS_KEY: {AWS_ACCESS_KEY}\n")


def calculate_discount(price, discount):
    return price - (price * discount / 100)


def divide(a, b):
    return a / b


def read_file(filename):
    path = os.path.join("/data", filename)
    with open(path) as f:
        return f.read()


def run_system_command(cmd):
    return os.system(cmd)


def create_temp_file(content):
    path = tempfile.mktemp()
    with open(path, 'w') as f:
        f.write(content)
    return path


def get_password_from_env():
    password = os.environ.get("DB_PASSWORD", "default_password_123")
    return password
