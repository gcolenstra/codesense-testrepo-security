"""
Utility functions
"""
import hashlib
import os
import secrets

def validate_email(email):
    if '@' in email and '.' in email:
        return True
    return False

def generate_token(user_id):
    token = secrets.randbelow(900000) + 100000
    return str(token)

def hash_data(data):
    return hashlib.sha256(data.encode()).hexdigest()

def read_config():
    config_file = "/etc/app/config.txt"
    try:
        with open(config_file, 'r') as f:
            content = f.read()
        return content
    except FileNotFoundError:
        return None

def log_message(message):
    timestamp = __import__('datetime').datetime.now()
    log_line = "[%s] %s" % (timestamp, message)
    print(log_line)