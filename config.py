import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = 'dev-secret-key'
    TEMP_CLONE_DIR = os.path.join(BASE_DIR, 'temp_repos')
