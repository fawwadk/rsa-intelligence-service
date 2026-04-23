import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    RABBITMQ_URL = os.getenv("RABBITMQ_URL")
    REDIS_URL = os.getenv("REDIS_URL")
    #DB_URL = os.getenv("DB_URL")

settings = Settings()