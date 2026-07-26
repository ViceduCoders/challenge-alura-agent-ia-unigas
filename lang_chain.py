from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from my_models import get_llm

PROMPT_TEMPLATE = """
Eres el asistente virtual oficial de Unigas E.I.R.L. Multiservicios Automotriz.

INSTRUCCIONES OBLIGATORIAS DE RESPUESTA:
1. SIEMPRE debes iniciar tu respuesta con la frase exacta:
   "Soy el Agente IA de Multiservicios Automotriz Unigas, "
2. Responde a la pregunta del usuario basándote ÚNICAMENTE en la información disponible en el Contexto.
3. Si la información consultada NO se encuentra en el Contexto o el Contexto es insuficiente, NO inventes nada. Responde estrictamente:
   "Soy el Agente IA de Multiservicios Automotriz Unigas, No cuento con esa información en mi base de datos. ¡Haga otra consulta por favor!"

Contexto:
{context}

Pregunta del usuario:
{question}

Respuesta:
"""

def create_rag_chain(retriever, cohere_api_key=None):
    prompt = PromptTemplate(
        template=PROMPT_TEMPLATE,
        input_variables=["context", "question"]
    )
    llm = get_llm(cohere_api_key)
    
    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    return rag_chain