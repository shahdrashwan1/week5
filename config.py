import os

class Config:
   # Secret key for Flask sessions
   SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess'

   # Database Configuration (SQLite)
   SQLALCHEMY_DATABASE_URI = 'sqlite:///site.db'
   SQLALCHEMY_TRACK_MODIFICATIONS = False

   # New Addition for Step 6: JWT Configuration
   # This key is used to sign the identity tokens
   JWT_SECRET_KEY = 'super-secret-key-change-this'