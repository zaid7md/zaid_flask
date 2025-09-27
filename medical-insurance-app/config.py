# Configuration for the Medical Insurance App
import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key')
    MODEL_PATH = os.environ.get('MODEL_PATH', 'model/model.pkl')
    # Add more config as needed
