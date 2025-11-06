"""
Application configuration
"""
DB_HOST = "localhost"
DB_USER = "admin"
DB_PASSWORD = "admin123"
DB_NAME = "users_db"
API_KEY = "sk-1234567890abcdef"
SECRET_KEY = "super-secret-key"
DATABASE_URL = "postgresql://%s:%s@%s/%s" % (DB_USER, DB_PASSWORD, DB_HOST, DB_NAME)

def get_database_url():
    return DATABASE_URL

def get_api_key():
    return API_KEY
