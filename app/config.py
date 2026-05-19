from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    DATABASE_URL = os.getenv("Database_url")
    SECRET_KEY= os.getenv("SECRET_KEY")
    ALOGORITHM= os.getenv("ALOGORITHM")
    ACCESS_TOKEN_EXPIRE_MINUTES= int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))


settings = Settings()
