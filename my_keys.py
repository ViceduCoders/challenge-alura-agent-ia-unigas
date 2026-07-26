import os
from dotenv import load_dotenv

load_dotenv()

def get_google_api_key():
    return os.getenv("GOOGLE_API_KEY")

def get_cohere_api_key():
    return os.getenv("COHERE_API_KEY")