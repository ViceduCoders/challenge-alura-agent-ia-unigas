import os
import streamlit as st
from dotenv import load_dotenv
from rag_engine import load_vectorstore
from lang_chain import create_rag_chain

# Cargar variables de entorno (.env)
load_dotenv()

st.set_page_config(page_title="Asistente Virtual Unigas AI", page_icon="🚗")

st.title("🚗 Asistente Virtual Unigas AI")
st.write("Bienvenido, soy el asistente virtual de Multiservicios Automotriz Unigas E.I.R.L.")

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

# --- SECCIÓN DE AUTOAYUDA (PREGUNTAS FRECUENTES) ---
st.markdown("### 💡 Preguntas frecuentes")

# Definir las 3 preguntas
pregunta_1 = "¿Qué servicios ofrecen en Multiservicios Automotriz Unigas?"
pregunta_2 = "¿Cuáles son sus horarios de atención y números de contacto?"
pregunta_3 = "¿Dónde están ubicados y cuáles son los medios de pago?"

pregunta_seleccionada = None

# Organizar en 3 columnas
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🛠️ Ver Servicios", use_container_width=True):
        pregunta_seleccionada = pregunta_1

with col2:
    if st.button("🕒 Horarios y Contacto", use_container_width=True):
        pregunta_seleccionada = pregunta_2

with col3:
    if st.button("📍 Ubicación y Pagos", use_container_width=True):
        pregunta_seleccionada = pregunta_3

st.divider()

# --- HISTORIAL DE CONVERSACIÓN ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# Mostrar el historial de mensajes guardados
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# --- MANEJO DE ENTRADA (BOTONES O CHAT INPUT) ---
prompt_input = st.chat_input("¿En qué puedo ayudarte hoy?")

# Determinar qué prompt procesar (el del botón o el del chat_input)
prompt = pregunta_seleccionada or prompt_input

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