import pandas as pd

#Recibe un archivo subido por Streamlit y devuelve un DataFrame de Pandas.
def cargar_datos(archivo_subido):

    if archivo_subido is None:
        return None, "No se ha subido ningún archivo."
    
    try:
        # Leemos el CSV
        df = pd.read_csv(archivo_subido)
        return df, None
    except Exception as e:
        return None, f"Error leyendo el CSV: {e}"


#Devuelve un resumen estadístico básico en texto para que la IA lo entienda.
def obtener_resumen(df):
    if df is not None:
        buffer = []
        buffer.append(f"Columnas: {list(df.columns)}")
        buffer.append(f"Filas: {len(df)}")
        buffer.append("Ejemplo de datos:")
        buffer.append(df.to_markdown()) # Formato tabla para que Llama lo lea bien
        return "\n".join(buffer)
    return "DataFrame vacío."