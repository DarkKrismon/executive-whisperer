import os
import azure.cognitiveservices.speech as speechsdk
from dotenv import load_dotenv

# Cargar entorno al importar el archivo
load_dotenv()

# Escucha el micrófono por defecto y devuelve el texto reconocido.
def escuchar_microfono():

    # 1. Validar claves de Azure
    speech_key = os.getenv("SPEECH_KEY")
    speech_region = os.getenv("SPEECH_REGION")

    if not speech_key or not speech_region:
        return None, "Faltan las claves SPEECH_KEY o SPEECH_REGION en el .env"

    try:
        # 2. Configurar Azure
        speech_config = speechsdk.SpeechConfig(subscription=speech_key, region=speech_region)
        speech_config.speech_recognition_language = "es-ES" # Español de España

        # 3. Configurar de Reconocimiento de Audio
        audio_config = speechsdk.audio.AudioConfig(use_default_microphone=True)
        recognizer = speechsdk.SpeechRecognizer(speech_config=speech_config, audio_config=audio_config)

        # 4. Escuchar, bloqueando el resto hasta que haya silencio
        print("Escuchando...") 
        result = recognizer.recognize_once_async().get()

        # 5. Procesar resultado
        if result.reason == speechsdk.ResultReason.RecognizedSpeech:
            return result.text, None
        
        elif result.reason == speechsdk.ResultReason.NoMatch:
            return None, "No se escuchó nada o no se entendió."
        
        elif result.reason == speechsdk.ResultReason.Canceled:
            cancellation = result.cancellation_details
            return None, f"Error de Azure: {cancellation.error_details}"
            
    except Exception as e:
        return None, f"Error crítico en el servicio de voz: {str(e)}"