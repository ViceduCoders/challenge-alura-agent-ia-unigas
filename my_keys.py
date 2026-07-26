import os
from dotenv import load_dotenv

load_dotenv()


def get_cohere_api_key():
    """Retorna la API Key de Cohere desde el archivo .env."""
    return os.getenv("COHERE_API_KEY")