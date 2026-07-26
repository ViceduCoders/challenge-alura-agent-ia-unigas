import os
import glob
from langchain_community.document_loaders import CSVLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from my_models import get_embeddings

def load_documents(data_dir="data"):
    documentos = []
    
    # 1. Cargar CSV
    csv_path = os.path.join(data_dir, "documentacion_unigas.csv")
    if os.path.exists(csv_path):
        try:
            loader_csv = CSVLoader(file_path=csv_path, encoding="utf-8")
            documentos.extend(loader_csv.load())
        except UnicodeDecodeError:
            loader_csv = CSVLoader(file_path=csv_path, encoding="latin-1")
            documentos.extend(loader_csv.load())

    # 2. Cargar PDFs
    archivos_pdf = glob.glob(os.path.join(data_dir, "*.pdf"))
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)

    for pdf_path in archivos_pdf:
        loader_pdf = PyPDFLoader(pdf_path)
        pdf_docs = loader_pdf.load()
        pdf_chunks = text_splitter.split_documents(pdf_docs)
        documentos.extend(pdf_chunks)

    return documentos

def build_vectorstore(data_dir="data", save_path="faiss_index", cohere_api_key=None):
    docs = load_documents(data_dir)
    if not docs:
        raise ValueError(f"No se encontraron documentos CSV o PDF validos en la carpeta '{data_dir}'.")
    
    embeddings = get_embeddings(cohere_api_key)
    vectorstore = FAISS.from_documents(docs, embeddings)
    if save_path:
        vectorstore.save_local(save_path)
    return vectorstore

def load_vectorstore(save_path="faiss_index", cohere_api_key=None):
    if not os.path.exists(save_path):
        # Si no existe el índice FAISS guardado, lo construye automáticamente
        return build_vectorstore(save_path=save_path, cohere_api_key=cohere_api_key)
        
    embeddings = get_embeddings(cohere_api_key)
    return FAISS.load_local(
        save_path, 
        embeddings, 
        allow_dangerous_deserialization=True
    )