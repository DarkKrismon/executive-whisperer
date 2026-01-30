# 🎙️ The Executive Whisperer
> **Tu Asistente de Data Science Personal y Privado**

[![Ver Demo en Video](https://img.youtube.com/vi/OpfMoLNLgiY/0.jpg)](https://www.youtube.com/watch?v=OpfMoLNLgiY)

> *Haz clic en la imagen para ver la demo de voz y gráficos en tiempo real.*

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)
![Ollama](https://img.shields.io/badge/AI-Ollama%20Local-orange)
![Azure](https://img.shields.io/badge/Voice-Azure%20Speech-blueviolet)

## 📖 Descripción
**The Executive Whisperer** es una aplicación de análisis de datos multimodal que permite a ejecutivos interactuar con sus datasets mediante **voz natural**. 

A diferencia de las soluciones tradicionales de BI (Business Intelligence), esta herramienta no requiere conocimientos de SQL o Python por parte del usuario. Utiliza un **LLM Local (Llama 3)** para interpretar preguntas complejas, generar código Python en tiempo real y ejecutarlo en un entorno seguro para visualizar resultados.

## 🏗️ Arquitectura Técnica

El proyecto sigue una arquitectura modular para asegurar la escalabilidad y el mantenimiento:



1.  **Input Multimodal:** El usuario puede escribir o hablar (procesado por **Azure Speech SDK** para baja latencia).
2.  **Orquestador:** **Streamlit** gestiona el estado de la sesión y la interfaz visual.
3.  **Cerebro (LLM):** **Ollama (Llama 3)** recibe el contexto del DataFrame y la pregunta del usuario.
4.  **Code Interpreter:** Un módulo de ejecución aislado (`code_service.py`) limpia, valida y ejecuta el código Python generado por la IA.
5.  **Output:** Se generan gráficos de `matplotlib` o respuestas de texto que se renderizan en la UI.

## 🛠️ Stack Tecnológico

* **Lenguaje:** Python
* **Frontend:** Streamlit (Gestión de estado `session_state` y UI reactiva).
* **Inteligencia Artificial:** Ollama (Llama 3) corriendo localmente para privacidad de datos.
* **Servicios Cloud:** Azure Cognitive Services (Speech-to-Text).
* **Ciencia de Datos:** Pandas & Matplotlib.

## 🚀 Instalación y Uso

1.  **Clonar el repositorio:**
    ```bash
    git clone [https://github.com/DarkKrismon/executive-whisperer.git](https://github.com/DarkKrismon/executive-whisperer.git)
    ```

2.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configurar secretos:**
    Crea un archivo `.env` con tus claves de Azure:
    ```env
    SPEECH_KEY=tu_clave_azure
    SPEECH_REGION=tu_region
    ```

4.  **Ejecutar la aplicación:**
    ```bash
    streamlit run app.py
    ```

## 🛡️ Seguridad y Privacidad
Este proyecto fue diseñado con la privacidad en mente (`Privacy by Design`). Al utilizar **Ollama** localmente, los datos sensibles del CSV **nunca salen del ordenador del usuario** hacia APIs de terceros (como OpenAI), garantizando la confidencialidad de la información financiera.

---
*Desarrollado por Juan Ramón Torres Martínez - 2025*