import streamlit as st
import os
from dotenv import load_dotenv
from rag_engine import build_vectorstore, load_vectorstore
from lang_chain import create_rag_chain

# Forzar limpieza de caché de recursos al inicio
st.cache_resource.clear()

load_dotenv()

st.set_page_config(
    page_title="Unigas AI Agent",
    page_icon="🚗",
    layout="centered"
)

st.title("🚗 Unigas E.I.R.L. - Asistente Virtual")
st.write("Bienvenido al servicio informativo de Multiservicios Automotriz Unigas.")

# Carga segura de variables (funciona localmente con .env y en Streamlit Cloud con secrets)
try:
    google_key = st.secrets.get("GOOGLE_API_KEY", os.getenv("GOOGLE_API_KEY"))
    cohere_key = st.secrets.get("COHERE_API_KEY", os.getenv("COHERE_API_KEY"))
except Exception:
    google_key = os.getenv("GOOGLE_API_KEY")
    cohere_key = os.getenv("COHERE_API_KEY")


@st.cache_resource
def init_rag():
    if os.path.exists("faiss_index"):
        vectorstore = load_vectorstore(cohere_api_key=cohere_key)
    else:
        vectorstore = build_vectorstore(cohere_api_key=cohere_key)
    retriever = vectorstore.as_retriever(search_kwargs={"k": 5})
    return create_rag_chain(retriever, google_api_key=google_key)

if google_key and cohere_key:
    rag_chain = init_rag()

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("¿En qué puedo ayudarte hoy?"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Consultando base de conocimientos..."):
                response = rag_chain.invoke(prompt)
                st.markdown(response)
        
        st.session_state.messages.append({"role": "assistant", "content": response})
else:
    st.error("Falta configurar las API Keys en el archivo `.env`.")