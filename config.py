import os
class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DATABASE URL', 'postgresql://vaishnavii_patange@localhost:5432/adas_db'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = 'adas-secret-key'