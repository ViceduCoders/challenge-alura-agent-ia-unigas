import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_cohere import CohereEmbeddings

load_dotenv()

def get_llm(google_api_key=None):
    api_key = google_api_key or os.getenv("GOOGLE_API_KEY")
    return ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        temperature=0.0,
        google_api_key=api_key
    )

def get_embeddings(cohere_api_key=None):
    api_key = cohere_api_key or os.getenv("COHERE_API_KEY")
    return CohereEmbeddings(
        model="embed-multilingual-v3.0",
        cohere_api_key=api_key
    )