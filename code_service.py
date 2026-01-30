import re
import pandas as pd
import matplotlib.pyplot as plt

def ejecutar_codigo_generado(codigo_texto, df):
    # 1. Limpieza: Buscamos el código que hay entre ```python y ```
    patron = r"```python(.*?)```"
    bloques = re.findall(patron, codigo_texto, re.DOTALL)
    
    if not bloques:
        return None, "No encontré bloque de código ```python."

    codigo_limpio = bloques[0].strip()
    
    # Si la IA pone plt.show(), rompe el gráfico. Forzamos su borrado para que no desaparezca instantaneamente
    codigo_limpio = codigo_limpio.replace("plt.show()", "")
    
    # 2. Preparar el entorno
    # Creo una figura nueva al principio del entorno
    plt.figure() 
    
    local_vars = {
        "pd": pd,
        "plt": plt,
        "df": df
    }
    
    try:
        # 3. Ejecutar
        exec(codigo_limpio, {}, local_vars)
        
        # 4. Capturar el gráfico
        fig = plt.gcf() 
        
        # Control de errores: Verificar si tiene contenido
        if not fig.get_axes():
            return None, "El código se ejecutó pero el gráfico está en blanco."
            
        return fig, None

    except Exception as e:
        return None, f"Error de Python al ejecutar el gráfico: {e}"