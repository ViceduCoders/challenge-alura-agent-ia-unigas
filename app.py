import os
import streamlit as st
from dotenv import load_dotenv
from rag_engine import load_vectorstore
from lang_chain import create_rag_chain

# Cargar variables de entorno (.env)
load_dotenv()

st.set_page_config(page_title="Unigas EIRL - Asistente Virtual", page_icon="🚗")

st.title("🚗 Unigas EIRL - Asistente Virtual")
st.write("Bienvenido al servicio informativo de Multiservicios Automotriz Unigas.")

# Inicializar y cachear la cadena RAG con Cohere
@st.cache_resource
def init_rag():
    vectorstore = load_vectorstore()
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    return create_rag_chain(retriever)

try:
    rag_chain = init_rag()
except Exception as e:
    st.error(f"Error al inicializar el sistema RAG: {e}")
    st.stop()

# Inicializar historial de conversación en la sesión
if "messages" not in st.session_state:
    st.session_state.messages = []

# Mostrar el historial de mensajes guardados
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Entrada de la consulta del usuario
prompt = st.chat_input("¿En qué puedo ayudarte hoy?")
if prompt:
    # Registrar y mostrar mensaje del usuario
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    # Generar y mostrar respuesta del asistente
    with st.chat_message("assistant"):
        with st.spinner("Consultando la base de datos de Unigas..."):
            response = rag_chain.invoke(prompt)
            # Extraer el texto de la respuesta si es un objeto AIMessage o un diccionario
            answer_text = response.content if hasattr(response, "content") else str(response)
            st.write(answer_text)
            
    # Registrar respuesta en el historial
    st.session_state.messages.append({"role": "assistant", "content": answer_text})