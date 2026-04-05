
import os

class Config:
    SECRET_KEY = "mindscan_secret"
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(os.getcwd(), 'instance', 'mindscan.db')}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
