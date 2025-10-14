import streamlit as st
from transformers import pipeline

# -------------------------------------------------------
# CONFIGURACIÓN DE LA PÁGINA
# -------------------------------------------------------
st.set_page_config(page_title="Preguntas y Respuestas con IA", page_icon="🖥️")

# Sidebar (barra lateral a la izquierda)
with st.sidebar:
    st.image("logo_ia.png", use_container_width=True)  
    st.markdown("### 🖥️ Página de ensayo")
    st.markdown("Desarrollado por **Alejandra Pamela Martínez Gonzales**")

# -------------------------------------------------------
# CUERPO PRINCIPAL
# -------------------------------------------------------
st.info("Curso: IA desde cero (Sesión 3)")
st.title("Preguntas y Respuestas Cortas")
st.write("""
Esta herramienta permite realizar preguntas cortas y obtener respuestas breves
utilizando un modelo de lenguaje preentrenado basado en *Transformers*.
""")

# -------------------------------------------------------
# CARGA DEL MODELO DE IA
# -------------------------------------------------------
st.write("Cargando modelo de IA...")
qa_model = pipeline("text2text-generation", model="google/flan-t5-base")

st.success("Modelo cargado correctamente. Ya puedes realizar tus preguntas.")

# -------------------------------------------------------
# INTERFAZ DE USUARIO
# -------------------------------------------------------
st.header("Pregunta")

pregunta = st.text_input("Escribe tu pregunta corta aquí:", "")

if st.button("Obtener respuesta"):
    if pregunta.strip() == "":
        st.warning("Por favor, escribe una pregunta antes de continuar.")
    else:
        with st.spinner("Generando respuesta..."):
            respuesta = qa_model(pregunta, max_length=50, do_sample=True)[0]['generated_text']
        st.success("Respuesta:")
        st.write(respuesta)

# -------------------------------------------------------
# PIE DE PÁGINA
# -------------------------------------------------------
st.markdown("""
---
**Nota:** Esta versión no requiere subir archivos PDF ni cortar texto.  
El modelo responde directamente a tus preguntas usando generación de texto.
""")
