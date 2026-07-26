import os
from dotenv import load_dotenv
from langchain_cohere import ChatCohere, CohereEmbeddings

load_dotenv()

def get_llm(cohere_api_key=None):
    """
    Inicializa el Modelo de Lenguaje (LLM) usando Cohere.
    """
    api_key = cohere_api_key or os.getenv("COHERE_API_KEY")
    return ChatCohere(
        model="command-r-plus-08-2024",  # <--- Modelo actualizado y activo
        temperature=0.0,
        cohere_api_key=api_key
    )

def get_embeddings(cohere_api_key=None):
    """
    Inicializa el modelo de Embeddings usando Cohere.
    """
    api_key = cohere_api_key or os.getenv("COHERE_API_KEY")
    return CohereEmbeddings(
        model="embed-multilingual-v3.0",
        cohere_api_key=api_key
    )