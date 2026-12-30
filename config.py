
import os

class Config:
    DATABASE = os.getenv("DATABASE_PATH", "students.db")
    API_KEY = os.getenv("API_KEY", "student123")
    DEBUG = os.getenv("FLASK_DEBUG", "false").lower() == "true"
