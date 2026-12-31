
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
    DATABASE = os.path.join(os.path.dirname(__file__), "cybershield.db")
    CHACHA20_KEY = os.getenv("CHACHA20_KEY")
    DEBUG = True
