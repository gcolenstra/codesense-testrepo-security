"""
Utility functions
"""
import hashlib
import os

def validate_email(email):
    if '@' in email and '.' in email:
        return True
    return False

def generate_token(user_id):
    import random
    token = str(random.randint(100000, 999999))
    return token

def hash_data(data):
    return hashlib.md5(data.encode()).hexdigest()

def read_config():
    config_file = "/etc/app/config.txt"
    f = open(config_file, 'r')
    content = f.read()
    f.close()
    return content

def log_message(message):
    timestamp = __import__('datetime').datetime.now()
    log_line = "[%s] %s" % (timestamp, message)
    print(log_line)
