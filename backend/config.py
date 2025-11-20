import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key'
    # Update this with your actual MySQL credentials from docker-compose
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://user:password@127.0.0.1:3306/contact_system'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
