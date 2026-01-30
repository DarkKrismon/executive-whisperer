# Utilizo streamlit como frontend porque permite prototipar rápido sin tocar HTML/CSS
import streamlit as st
# Uso ollama como IA para el procesamiento de datos
import ollama

# CONEXIONES:
# Voice Service procesa la voz a través de Azure y la transcribe
from voice_service import escuchar_microfono
# Data Service obtiene el csv y lo adapta
from data_service import cargar_datos, obtener_resumen
# Code Service permite coger el texto generado por la IA y ejecutarlo para crear gráficos
from code_service import ejecutar_codigo_generado
# Instrucciones nos permite modificar los prompt que le adjuntamos a la IA
from instrucciones import instruccion_base 

# --- CONFIGURACIÓN ---
st.set_page_config(page_title="Executive Whisperer", page_icon="💻")
st.title("🎙️ The Executive Whisperer")
st.caption("Tu Asistente en DataScience personal")

# --- INICIALIZACIÓN DE MEMORIA ---
# Esto le añade el prompt a la IA después de cada recarga
if "messages" not in st.session_state:
    st.session_state["messages"] = [{"role": "system", "content": instruccion_base}]

# --- MOSTRAR HISTORIAL E IMÁGENES ---
# Este bucle es el responsable de que tanto el gráfico como los mensajes se mantengan en pantalla tras recargar
for msg in st.session_state["messages"]:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.write(msg["content"])
            if "grafico" in msg:
                st.pyplot(msg["grafico"])

# --- SIDEBAR ---
# Esta barra nos permite subir archivos tipo csv para que la IA los tenga en cuenta en sus respuestas
with st.sidebar:
    st.header("📂 Tus Datos")
    archivo = st.file_uploader("Adjunta tu CSV", type=["csv"])
    
    if archivo:
        df, error = cargar_datos(archivo)
        if error:
            st.error(error)
        else:
            st.success("¡Datos cargados!")
            st.session_state["dataframe"] = df
            st.dataframe(df.head())
            
            # Se actualiza la instrucción del sistema con los datos nuevos
            resumen = obtener_resumen(df)
            contexto = f"\n\nDATOS CARGADOS:\n{resumen}"
            # Sobreescribimos el mensaje base con: Instrucción base + Datos
            st.session_state["messages"][0]["content"] = instruccion_base + contexto

# --- INPUT ---
# Hay dos tipos de interacción: col1 = texto, col2 = audio
col1, col2 = st.columns([0.85, 0.15])
with col1:
    prompt_usuario = st.chat_input("Escribe tu orden...")
with col2:
    st.write("")
    st.write("")
    boton_voz = st.button("🎙️")

# --- POST-INPUTS ---
# Se porocesa el audio y lo guardamos en la variable
input_final = None

if boton_voz:
    with st.spinner("👂 Escuchando..."):
        texto_voz, error = escuchar_microfono()
        if texto_voz:
            input_final = texto_voz
            st.success(f"Oído: {texto_voz}")
        elif error:
            st.error(error)

elif prompt_usuario:
    input_final = prompt_usuario

# --- PROCESAMIENTO ---
# Depués de tener el emnsaje de entrada procesamos el mensaje de salida
if input_final:
    # 1. Guardar el mensaje del usuario
    st.session_state["messages"].append({"role": "user", "content": input_final})
    with st.chat_message("user"):
        st.write(input_final)

    # 2. Procesamiento
    with st.chat_message("assistant"):
        with st.spinner("Generando..."):
            try:
                # LLamada a Ollama
                response = ollama.chat(model='llama3', messages=st.session_state["messages"])
                texto_ia = response['message']['content']

                # Detención de gráficos
                if "```python" in texto_ia:

                    fig, error = ejecutar_codigo_generado(texto_ia, st.session_state.get("dataframe"))
                    
                    if fig:
                        st.write("Aquí tienes tu gráfico:")
                        st.pyplot(fig)
                        
                        # Guardo el gráfico en el historial para que persista después del reset
                        st.session_state["messages"].append({
                            "role": "assistant",
                            "content": "Aquí tienes el gráfico solicitado:",
                            "grafico": fig # Guardamos el objeto figura
                        })
                    else:
                        # Prevención de errores
                        st.error(f"Falló el código: {error}")
                        st.code(texto_ia)
                        st.session_state["messages"].append({
                            "role": "assistant", 
                            "content": f"Intenté programar el gráfico pero falló: {error}"
                        })
                else:
                    # Texto normal
                    st.write(texto_ia)
                    st.session_state["messages"].append({"role": "assistant", "content": texto_ia})

            except Exception as e:
                st.error(f"Error crítico: {e}")

    # Recargar página
    st.rerun()