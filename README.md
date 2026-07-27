# 🚗 Multiservicios Automotriz Unigas E.I.R.L. - Asistente Virtual RAG

Asistente Virtual e Inteligente basado en una arquitectura RAG (Retrieval-Augmented Generation) para responder consultas técnicas, comerciales y financieras sobre los servicios de conversión a GLP de 5ta generación y venta de repuestos para la empresa **Multiservicios Automotriz Unigas E.I.R.L.**

---

## 📌 1. Descripción del Proyecto

El **Asistente Virtual Unigas** es un agente inteligente desarrollado para automatizar la atención al cliente de Multiservicios Automotriz Unigas E.I.R.L. 

La aplicación utiliza la técnica **RAG (Retrieval-Augmented Generation)** para consultar en tiempo real una base de datos vectorial construida a partir de la documentación corporativa oficial de la empresa (informes técnicos, catálogos comerciales y estructuras de datos). Esto permite al modelo responder preguntas con absoluta precisión técnica, ofreciendo además guardraíles para evitar alucinaciones cuando se realizan consultas fuera de contexto.

### Características Principales:
* **Módulos de Autoayuda:** Botones interactivos de consultas rápidas en la interfaz para mejorar la experiencia de usuario.
* **Procesamiento Multiformato:** Lectura e indexación de archivos PDF y datos estructurados CSV.
* **Precisión sin Alucinaciones:** Respuestas fundamentadas únicamente en la documentación oficial de la empresa.
* **Historial de Conversación:** Mantenimiento del flujo de diálogo durante la sesión interactiva.

---

## 🏗️ 2. Arquitectura del Sistema

El pipeline RAG funciona mediante el flujo estandarizado de recuperación y generación asistida:

```text
[Documentos Corporativos]
   (PDFs & CSV)
        │
        ▼
[Document Loaders & Text Splitter]
   (RecursiveCharacterTextSplitter)
        │
        ▼
[Embeddings Cohere]
   (embed-multilingual-v3.0)
        │
        ▼
[Vectorstore Local]
   (FAISS Index)
        │
        ▼ ◄── [Consulta del Usuario (Streamlit UI / Botones)]
[Retriever (Top-K Similarity Search)]
        │
        ▼
[LLM Cohere + Prompt Guardrails]
   (command-r-plus-08-2024)
        │
        ▼
[Respuesta Final en Streamlit UI]
```
## 🛠️ 3. Tecnologías Utilizadas

* **Lenguaje de Programación:** Python 3.12
* **Framework Web Frontend:** [Streamlit](https://streamlit.io/)
* **Orquestador RAG:** [LangChain](https://www.langchain.com/) (`langchain-community`, `langchain-cohere`)
* **Modelos de IA (Cohere):**
  * **LLM:** `command-r-plus-08-2024`
  * **Embeddings:** `embed-multilingual-v3.0`
* **Base de Datos Vectorial:** FAISS (`faiss-cpu`)
* **Lector de Documentos:** `PyPDFLoader`, `CSVLoader`
* **Gestión de Entorno:** `python-dotenv`

---

## 🚀 4. Instrucciones de Instalación y Ejecución Local

Sigue estos pasos para clonar y ejecutar el proyecto en tu máquina local:

### Prerrequisitos
* Python 3.12 instalado.
* Git instalado.
* Una API Key válida de [Cohere Platform](https://dashboard.cohere.com/).

### Paso 1: Clonar el Repositorio
```bash
git clone [https://github.com/TU_USUARIO/challenge-alura-agent-ia-unigas.git](https://github.com/TU_USUARIO/challenge-alura-agent-ia-unigas.git)
cd challenge-alura-agent-ia-unigas
```
### Paso 2: Crear y Activar el Entorno Virtual
* **En Windows (PowerShell):**
  ```powershell
  python -m venv venv
  .\venv\Scripts\Activate.ps1
  ```
* **En Linux / macOS:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate}
  ```
### Paso 3: Instalar Dependencias
```bash
pip install -r requirements.txt
```
### Paso 4: Configurar Variables de Entorno
Crea un archivo llamado `.env` en la raíz del proyecto con la siguiente variable:
```env
COHERE_API_KEY=tu_api_key_de_cohere_aqui
```
### Paso 5: Ejecutar la Aplicación Streamlit
```bash
python -m streamlit run app.py
```
Accede en tu navegador a `http://localhost:8501`.

---

## 💬 5. Ejemplos de Preguntas y Respuestas

### Ejemplo 1: Consulta de Servicios y Procesos (PDF Técnico)
* **Usuario:** *"¿Cuáles son los 5 pasos del proceso operativo de conversión a GLP que se aplican en el taller?"*
* **Asistente AI:** 
  > *"Los 5 pasos del proceso operativo de conversión a GLP en el taller son:*
  > 1. *Diagnóstico Electrónico y Prueba de Compresión Previa.*
  > 2. *Instalación de Componentes Mecánicos y Eléctricos.*
  > 3. *Programación y Calibración Digital por Software.*
  > 4. *Prueba de Ensayos Dinámicos y Control de Detección de Fugas.*
  > 5. *Inspección y Emisión de Certificado MTC."*

### Ejemplo 2: Análisis Económico y Retorno de Inversión (PDF Técnico)
* **Usuario:** *"¿En cuántos meses recupera la inversión de conversión un taxi y en cuántos un usuario particular?"*
* **Asistente AI:** 
  > *"Un taxi, como vehículo de trabajo, recupera el 100% del costo de conversión en un plazo de 2.5 a 3 meses. En el caso de un usuario particular (con un recorrido promedio de 1,200 km/mes), la inversión se amortiza en aproximadamente 6 a 8 meses."*

### Ejemplo 3: Consulta Comercial de Repuestos y Márgenes (PDF Repuestos)
* **Usuario:** *"¿Cuál es el margen bruto de ganancia y el costo promedio de entrada de los filtros de gas?"*
* **Asistente AI:** 
  > *"El margen bruto de ganancia para los filtros de gas (set líquido + gaseoso) es del 60% al 65%. El costo promedio de entrada se encuentra entre S/ 12.00 y S/ 18.00."*

### Ejemplo 4: Cobertura Logística (PDF Repuestos)
* **Usuario:** *"¿A qué ciudades de provincias realizan envíos nacionales y en cuánto tiempo llegan los despachos?"*
* **Asistente AI:** 
  > *"Los envíos nacionales se realizan a las siguientes ciudades: Trujillo, Arequipa, Huancayo, Chiclayo, Piura y Cusco. El tiempo de entrega es de 24 a 48 horas."*

---

## 🛡️ 6. Consultas Fuera de Contexto

El sistema incluye restricciones en su *prompt* corporativo para garantizar que el asistente no invente información ni responda temas ajenos a la empresa.

* **Usuario:** *"¿Cuál es la capital de Francia?"*
* **Asistente AI:** 
  > *"Soy el Agente IA de Multiservicios Automotriz Unigas, No cuento con esa información en mi base de datos. ¡Haga otra consulta por favor!"*

---

## ✒️ Autor
Desarrollado por **Victor Eduardo** como parte del **Desafío ONE (Oracle Next Education - Alura Latam)**.

















